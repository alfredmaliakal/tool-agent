"""
Toy Agent Runtime - A modular agent system that can handle user inputs and call tools.

This implementation provides:
- An Agent class that processes user inputs
- AI/LLM configuration system for plug-and-play AI agents
- Tool management using dictionary structure
- Intelligent reasoning that uses AI when available, falls back to keywords
"""

from typing import Dict, Callable, Any, Optional
from tool_decorator import Tool, tool
from tools import TOOLS_DICT, get_available_tools
from ai_config import AIConfigManager


def execute_tool_call(tool_name: str, tools: Dict[str, Tool], response_prefix: str = "Using") -> str:
    """
    Execute a tool call and return formatted result.
    Common utility function for calling tools with error handling.
    """
    if tool_name not in tools:
        return f"Tool '{tool_name}' not available."
    
    try:
        result = tools[tool_name].call()
        return f"{response_prefix} {tool_name}: {result}"
    except Exception as e:
        return f"Error calling tool {tool_name}: {str(e)}"


def determine_tool_from_keywords(user_input: str) -> tuple[bool, str]:
    """
    Determine which tool to use based on keyword matching.
    Common logic for keyword-based tool selection.
    """
    user_input_lower = user_input.lower()
    
    # Simple reasoning: check for keywords to decide which tool to call
    if "time" in user_input_lower:
        return True, "get_time"
    elif "date" in user_input_lower:
        return True, "get_date"
    elif "datetime" in user_input_lower:
        return True, "get_datetime"
    elif "timestamp" in user_input_lower:
        return True, "get_timestamp"
    
    return False, ""


def format_tool_response(tool_name: str, result: str) -> str:
    """
    Format tool response with appropriate prefix.
    Common utility for consistent tool response formatting.
    """
    response_formats = {
        "get_time": f"The current time is: {result}",
        "get_date": f"Today's date is: {result}",
        "get_datetime": f"Current date and time: {result}",
        "get_timestamp": f"Current timestamp: {result}"
    }
    
    return response_formats.get(tool_name, f"Tool result: {result}")


class Agent:
    """
    A modular agent that can process user inputs and call registered tools.
    
    The agent uses AI/LLM when available to decide whether to:
    1. Call a registered tool, or
    2. Generate a response using AI
    
    Falls back to keyword matching when no AI agent is configured.
    """
    
    def __init__(self, config_file: str = "ai_config.json"):
        self.tools: Dict[str, Tool] = {}
        self.default_response = "I'm a simple agent. I can help with time and date queries. Try asking me about the current time or date!"
        
        # Initialize AI configuration manager
        self.ai_manager = AIConfigManager()
        self.ai_manager.load_config(config_file)
        
        # Load tools from the tools dictionary
        self._load_tools_from_dict()
    
    def _load_tools_from_dict(self):
        """Load tools from the tools dictionary."""
        available_tools = get_available_tools()
        for tool_name, tool_func in available_tools.items():
            if hasattr(tool_func, '_tool_metadata'):
                metadata = tool_func._tool_metadata
                tool_obj = Tool(
                    func=tool_func,
                    name=metadata['name'],
                    description=metadata['description'],
                    parameters=metadata['parameters']
                )
                self.tools[tool_name] = tool_obj
                print(f"Loaded tool: {tool_name} - {metadata['description']}")
    
    def register_tool(self, func: Callable):
        """
        Register a function as a tool using the @tool decorator metadata.
        
        Args:
            func: A function decorated with @tool
        """
        if not hasattr(func, '_tool_metadata'):
            raise ValueError(f"Function {func.__name__} must be decorated with @tool")
        
        metadata = func._tool_metadata
        tool_obj = Tool(
            func=func,
            name=metadata['name'],
            description=metadata['description'],
            parameters=metadata['parameters']
        )
        self.tools[metadata['name']] = tool_obj
        print(f"Registered tool: {metadata['name']} - {metadata['description']}")
    
    def handle(self, user_input: str) -> str:
        """
        Process user input and return a response.
        
        Args:
            user_input: The user's input string
            
        Returns:
            A response string, either from a tool call or AI/LLM response
        """
        # Check if we have an active AI agent
        if self.ai_manager.has_active_agent():
            return self._handle_with_ai(user_input)
        else:
            return self._handle_with_keywords(user_input)
    
    def _handle_with_ai(self, user_input: str) -> str:
        """Handle user input using AI agent with enhanced prompt-based reasoning."""
        ai_agent = self.ai_manager.get_active_agent()
        
        # Check if this is a real AI agent (not mock) and has API key
        is_real_ai = (hasattr(ai_agent, 'api_key') and 
                     ai_agent.api_key and 
                     ai_agent.config.get('type') != 'mock')
        
        if is_real_ai:
            print(f"[DEBUG] Real AI Agent: {ai_agent.name}")
            # For real AI agents, use prompt-based reasoning
            return self._handle_with_real_ai(user_input, ai_agent)
        else:
            print(f"[DEBUG] Mock AI Agent: {ai_agent.name}")
            # For mock agents, use the existing logic
            should_use_tool, tool_name = ai_agent.should_use_tool(user_input, self.tools)
            
            if should_use_tool:
                # Use common tool execution function
                return execute_tool_call(tool_name, self.tools, "Using")
            else:
                # Use AI to generate response
                return ai_agent.generate_response(user_input, self.tools)
    
    def _handle_with_real_ai(self, user_input: str, ai_agent) -> str:
        """Handle user input using real AI agent with prompt-based tool selection."""
        # Extract tools description for the prompt
        tools_description = ai_agent.extract_tools_description(self.tools)
        
        # In a real implementation, you would:
        # 1. Create a prompt with tools description and user input
        # 2. Send to AI API (OpenAI/Anthropic)
        # 3. Parse the response to determine if it's a tool name or direct response
        
        # For now, simulate the AI response
        print(f"[DEBUG] Real AI Agent: {ai_agent.name}")
        print(f"[DEBUG] Tools available: {tools_description}")
        print(f"[DEBUG] User input: {user_input}")
        
        # Use common tool selection logic
        should_use_tool, tool_name = determine_tool_from_keywords(user_input)

        should_use_tool = False;
        
        if should_use_tool:
            # AI decided to use a tool
            return execute_tool_call(tool_name, self.tools, "AI Agent used")
        else:
            # AI decided to provide a direct response
            return ai_agent.generate_response(user_input, self.tools)
    
    def _handle_with_keywords(self, user_input: str) -> str:
        """Handle user input using keyword matching (fallback)."""
        # Use common tool selection logic
        should_use_tool, tool_name = determine_tool_from_keywords(user_input)
        
        if should_use_tool:
            # Use common tool execution with formatted response
            if tool_name in self.tools:
                try:
                    result = self.tools[tool_name].call()
                    return format_tool_response(tool_name, result)
                except Exception as e:
                    return f"Error calling {tool_name}: {str(e)}"
            else:
                return f"Tool '{tool_name}' not available."
        
        # If no specific tool matches, return default response
        return self.default_response
    
    def list_tools(self) -> str:
        """Return a list of available tools and their descriptions."""
        if not self.tools:
            return "No tools are currently registered."
        
        tool_list = "Available tools:\n"
        for name, tool_obj in self.tools.items():
            tool_list += f"- {name}: {tool_obj.description}\n"
        return tool_list.strip()
    
    def list_ai_agents(self) -> str:
        """Return a list of available AI agents."""
        agents = self.ai_manager.list_agents()
        if not agents:
            return "No AI agents are currently registered."
        
        agent_list = "Available AI agents:\n"
        for name, description in agents.items():
            active_indicator = " (ACTIVE)" if self.ai_manager.get_active_agent() == self.ai_manager.agents.get(name) else ""
            agent_list += f"- {name}: {description}{active_indicator}\n"
        return agent_list.strip()
    
    def set_ai_agent(self, agent_name: str) -> bool:
        """Set the active AI agent."""
        return self.ai_manager.set_active_agent(agent_name)


def main():
    """Example usage of the modular Agent system."""
    print("=== Modular Agent Runtime Demo ===\n")
    
    # Create an agent instance
    agent = Agent()
    
    print(f"\n{agent.list_tools()}\n")
    print(f"{agent.list_ai_agents()}\n")
    
    # Example interactions
    test_inputs = [
        "What time is it?",
        "Can you tell me the current time?",
        "What's today's date?",
        "I need to know the date",
        "Hello, how are you?",
        "What can you do?",
        "Show me the time please",
        "What's the current datetime?",
        "Give me a timestamp"
    ]
    
    print("=== Example Interactions ===")
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n{i}. User: {user_input}")
        response = agent.handle(user_input)
        print(f"   Agent: {response}")
    
    print("\n=== AI Agent Management ===")
    print("Available commands:")
    print("- 'switch <agent_name>' - Switch to a different AI agent")
    print("- 'list agents' - List available AI agents")
    print("- 'list tools' - List available tools")
    print("- 'quit' - Exit the program")
    
    print("\n=== Interactive Mode ===")
    print("You can now type your own questions or commands:")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            elif user_input.lower().startswith('switch '):
                agent_name = user_input[7:].strip()
                if agent.set_ai_agent(agent_name):
                    print(f"Switched to AI agent: {agent_name}")
                else:
                    print(f"Failed to switch to agent: {agent_name}")
            elif user_input.lower() == 'list agents':
                print(agent.list_ai_agents())
            elif user_input.lower() == 'list tools':
                print(agent.list_tools())
            elif user_input:
                response = agent.handle(user_input)
                print(f"Agent: {response}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
