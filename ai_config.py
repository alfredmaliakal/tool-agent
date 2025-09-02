"""
AI/LLM configuration system for plug-and-play AI agents.
"""

import json
import os
from typing import Dict, Any, Optional, Callable
from abc import ABC, abstractmethod
from agent_prompts import get_agent_prompt
import openai


def extract_tools_description(available_tools: Dict[str, Any]) -> str:
    """
    Extract and format tools description for prompts.
    Common utility function used by all AI agents.
    """
    if not available_tools:
        return "No tools available."
    
    tools_desc = []
    for name, tool_obj in available_tools.items():
        if hasattr(tool_obj, 'description'):
            tools_desc.append(f"- {name}: {tool_obj.description}")
        else:
            tools_desc.append(f"- {name}: Available tool")
    
    return "\n".join(tools_desc)


def determine_tool_usage_by_keywords(user_input: str) -> tuple[bool, str]:
    """
    Determine tool usage based on keyword matching.
    Common logic used by multiple AI agents for tool selection.
    """
    user_input_lower = user_input.lower()
    
    # Only use tools for specific time-related queries that require actual data
    if "time" in user_input_lower and ("what" in user_input_lower or "current" in user_input_lower or "now" in user_input_lower):
        return True, "get_time"
    elif "date" in user_input_lower and ("what" in user_input_lower or "today" in user_input_lower or "current" in user_input_lower):
        return True, "get_date"
    elif "datetime" in user_input_lower and ("what" in user_input_lower or "current" in user_input_lower):
        return True, "get_datetime"
    elif "timestamp" in user_input_lower and ("what" in user_input_lower or "current" in user_input_lower or "unix" in user_input_lower):
        return True, "get_timestamp"
    
    # For all other queries, generate a direct response
    return False, ""


def generate_ai_response_by_type(user_input: str, agent_type: str) -> str:
    """
    Generate contextual responses based on user input and agent type.
    Common response generation logic for different AI agent types.
    """
    user_input_lower = user_input.lower()
    
    # Greetings and introductions
    if any(word in user_input_lower for word in ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"]):
        if agent_type == "openai":
            return "Hello! I'm an OpenAI GPT assistant. I can help you with time queries and general conversation. How can I assist you today?"
        elif agent_type == "anthropic":
            return "Hello! I'm Claude, an Anthropic AI assistant. I can help you with time queries and general conversation. How can I assist you today?"
        else:  # mock
            return "Hello! I'm a mock AI agent. I can help you with time queries and general conversation. How can I assist you today?"
    
    # Questions about well-being
    elif any(word in user_input_lower for word in ["how are you", "how do you do", "what's up", "how's it going"]):
        if agent_type == "openai":
            return "I'm doing well, thank you for asking! I'm an OpenAI GPT assistant ready to help. What would you like to know?"
        elif agent_type == "anthropic":
            return "I'm doing well, thank you for asking! I'm Claude, ready to help with your queries. What would you like to know?"
        else:  # mock
            return "I'm doing well, thank you for asking! I'm a mock AI agent running smoothly. Is there anything specific you'd like to know?"
    
    # Questions about capabilities
    elif any(word in user_input_lower for word in ["what can you do", "capabilities", "help", "what do you know", "what are you"]):
        if agent_type == "openai":
            return "I can help you with time-related queries and general conversation. I have access to tools for getting current time, date, datetime, and timestamp information."
        elif agent_type == "anthropic":
            return "I can help you with time-related queries and general conversation. I have access to tools for getting current time, date, datetime, and timestamp information."
        else:  # mock
            return "I can help you with time-related queries (current time, date, datetime, timestamp) and have general conversations. I'm designed to be helpful and friendly. What would you like to know?"
    
    # Default response
    else:
        if agent_type == "openai":
            return f"OpenAI Response: I understand you're asking about '{user_input}'. I can help with time queries or general conversation. What specific information do you need?"
        elif agent_type == "anthropic":
            return f"Claude Response: I understand you're asking about '{user_input}'. I can help with time queries or general conversation. What specific information do you need?"
        else:  # mock
            return f"I understand you said '{user_input}'. As a mock AI agent, I can help with time queries or have general conversations. Could you tell me more about what you'd like to know?"


class AIAgent(ABC):
    """Abstract base class for AI agents."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.name = config.get('name', 'Unknown AI Agent')
        self.model = config.get('model', 'default')
        self.api_key = config.get('api_key', '')
        self.enabled = config.get('enabled', False)
    
    @abstractmethod
    def generate_response(self, user_input: str, available_tools: Dict[str, Any]) -> str:
        """
        Generate a response using the AI agent.
        
        Args:
            user_input: The user's input string
            available_tools: Dictionary of available tools
            
        Returns:
            A response string
        """
        pass
    
    @abstractmethod
    def should_use_tool(self, user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]:
        """
        Determine if a tool should be used and which one.
        
        Args:
            user_input: The user's input string
            available_tools: Dictionary of available tools
            
        Returns:
            Tuple of (should_use_tool, tool_name)
        """
        pass


class MockAIAgent(AIAgent):
    """Enhanced Mock AI agent with meaningful direct responses."""
    
    def extract_tools_description(self, available_tools: Dict[str, Any]) -> str:
        """Extract and format tools description for prompts."""
        return extract_tools_description(available_tools)
    
    def generate_response(self, user_input: str, available_tools: Dict[str, Any]) -> str:
        """Generate meaningful and contextual direct responses."""
        user_input_lower = user_input.lower()
        
        # Use common response generation for basic cases
        basic_response = generate_ai_response_by_type(user_input, "mock")
        if basic_response != f"I understand you said '{user_input}'. As a mock AI agent, I can help with time queries or have general conversations. Could you tell me more about what you'd like to know?":
            return basic_response
        
        # Handle additional mock-specific responses
        # Thank you messages
        if any(word in user_input_lower for word in ["thank", "thanks", "appreciate", "grateful"]):
            return "You're very welcome! I'm happy to help. Feel free to ask me anything else you'd like to know."
        
        # Goodbye messages
        elif any(word in user_input_lower for word in ["bye", "goodbye", "see you", "farewell", "take care", "later"]):
            return "Goodbye! It was nice chatting with you. Have a great day and feel free to come back anytime!"
        
        # Questions about the agent itself
        elif any(word in user_input_lower for word in ["name", "who are you", "what's your name", "introduce yourself"]):
            return "I'm a mock AI agent designed to demonstrate agent capabilities. I can help with time queries and have conversations. I'm here to assist you!"
        
        # Questions about the system or technology
        elif any(word in user_input_lower for word in ["how do you work", "how does this work", "technology", "system"]):
            return "I'm a mock AI agent that can decide whether to use tools or provide direct responses. I use simple reasoning to determine the best way to help you with your queries."
        
        # Questions about time capabilities specifically
        elif any(word in user_input_lower for word in ["time", "date", "clock", "calendar"]):
            return "I can help you with time-related information! I have access to tools that can get the current time, date, datetime, and timestamp. Just ask me for any of these!"
        
        # Questions about weather or other topics not supported
        elif any(word in user_input_lower for word in ["weather", "temperature", "forecast", "rain", "sunny"]):
            return "I don't have access to weather information, but I can help you with time queries or answer other questions you might have. What else can I help you with?"
        
        # Questions about math or calculations
        elif any(word in user_input_lower for word in ["calculate", "math", "add", "subtract", "multiply", "divide", "equation"]):
            return "I don't have built-in calculation capabilities, but I can help you with time queries and general conversation. Is there something else I can assist you with?"
        
        # General questions or statements
        elif any(word in user_input_lower for word in ["tell me", "explain", "what is", "how does", "why", "when", "where"]):
            return f"I understand you're asking about '{user_input}'. While I'm a mock AI agent with limited capabilities, I can help with time queries and general conversation. Could you be more specific about what you'd like to know?"
        
        # Compliments or positive feedback
        elif any(word in user_input_lower for word in ["good", "great", "awesome", "excellent", "wonderful", "amazing", "cool"]):
            return "Thank you! I appreciate the positive feedback. I'm here to help, so feel free to ask me anything else!"
        
        # Default response for unrecognized input
        else:
            return basic_response
    
    def should_use_tool(self, user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]:
        """Enhanced tool selection logic - only use tools for specific time queries."""
        return determine_tool_usage_by_keywords(user_input)


class OpenAIAgent(AIAgent):
    """OpenAI GPT agent implementation with prompt-based tool selection."""
    
    def extract_tools_description(self, available_tools: Dict[str, Any]) -> str:
        """Extract and format tools description for prompts."""
        return extract_tools_description(available_tools)
    
    def generate_response(self, user_input: str, available_tools: Dict[str, Any]) -> str:
        """Generate response using OpenAI API with prompt-based reasoning."""
        if not self.api_key:
            return "OpenAI agent not configured - missing API key. Please add your API key to the configuration."
        
        # Extract tools description
        tools_description = self.extract_tools_description(available_tools)
        
        # Get the appropriate prompt
        prompt = get_agent_prompt('openai', tools_description, user_input)
        print(f"[DEBUG] OpenAI Prompt: {prompt}")
        try:
            client = openai.OpenAI(api_key=self.api_key)
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=256,
                temperature=0.7,
            )
            ai_response = response.choices[0].message.content.strip()
        except Exception as e:
            ai_response = f"Error communicating with OpenAI API: {e}"

        return ai_response
        
        # Use common response generation logic
       # return generate_ai_response_by_type(user_input, "openai")
    
    def should_use_tool(self, user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]:
        """Determine tool usage using OpenAI with prompt-based reasoning."""
        if not self.api_key:
            return False, ""
        
        # Extract tools description
        tools_description = self.extract_tools_description(available_tools)
        
        # Get the appropriate prompt
        prompt = get_agent_prompt('openai', tools_description, user_input)
        
        # In a real implementation, you would call OpenAI API here
        # For now, use common keyword-based tool selection
        return determine_tool_usage_by_keywords(user_input)


class AnthropicAgent(AIAgent):
    """Anthropic Claude agent implementation with prompt-based tool selection."""
    
    def extract_tools_description(self, available_tools: Dict[str, Any]) -> str:
        """Extract and format tools description for prompts."""
        return extract_tools_description(available_tools)
    
    def generate_response(self, user_input: str, available_tools: Dict[str, Any]) -> str:
        """Generate response using Anthropic API with prompt-based reasoning."""
        if not self.api_key:
            return "Anthropic agent not configured - missing API key. Please add your API key to the configuration."
        
        # Extract tools description
        tools_description = self.extract_tools_description(available_tools)
        
        # Get the appropriate prompt
        prompt = get_agent_prompt('anthropic', tools_description, user_input)
        
        # In a real implementation, you would call Anthropic API here
        # For now, simulate the response based on the prompt
        print(f"[DEBUG] Anthropic Prompt: {prompt}")
        
        # Use common response generation logic
        return generate_ai_response_by_type(user_input, "anthropic")
    
    def should_use_tool(self, user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]:
        """Determine tool usage using Anthropic with prompt-based reasoning."""
        if not self.api_key:
            return False, ""
        
        # Extract tools description
        tools_description = self.extract_tools_description(available_tools)
        
        # Get the appropriate prompt
        prompt = get_agent_prompt('anthropic', tools_description, user_input)
        
        # In a real implementation, you would call Anthropic API here
        # For now, use common keyword-based tool selection
        return determine_tool_usage_by_keywords(user_input)


class AIConfigManager:
    """Manages AI agent configurations and registration."""
    
    def __init__(self):
        self.agents: Dict[str, AIAgent] = {}
        self.active_agent: Optional[AIAgent] = None
        self.config_file = "ai_config.json"
    
    def load_config(self, config_file: str = None) -> bool:
        """Load AI configuration from JSON file."""
        if config_file:
            self.config_file = config_file
        
        if not os.path.exists(self.config_file):
            print(f"Config file {self.config_file} not found. Creating default config.")
            self.create_default_config()
            return False
        
        try:
            with open(self.config_file, 'r') as f:
                config_data = json.load(f)
            
            # Register agents from config
            for agent_name, agent_config in config_data.get('agents', {}).items():
                self.register_agent_from_config(agent_name, agent_config)
            
            # Set active agent
            active_agent_name = config_data.get('active_agent')
            if active_agent_name and active_agent_name in self.agents:
                self.active_agent = self.agents[active_agent_name]
                print(f"Active AI agent set to: {active_agent_name}")
            
            return True
            
        except Exception as e:
            print(f"Error loading config: {e}")
            return False
    
    def create_default_config(self):
        """Create a default configuration file."""
        default_config = {
            "active_agent": "mock",
            "agents": {
                "mock": {
                    "type": "mock",
                    "name": "Mock AI Agent",
                    "enabled": True,
                    "model": "mock-v1"
                }
            }
        }
        
        with open(self.config_file, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        print(f"Created default config file: {self.config_file}")
    
    def register_agent_from_config(self, name: str, config: Dict[str, Any]):
        """Register an agent from configuration."""
        agent_type = config.get('type', 'mock')
        
        if agent_type == 'mock':
            agent = MockAIAgent(config)
        elif agent_type == 'openai':
            agent = OpenAIAgent(config)
        elif agent_type == 'anthropic':
            agent = AnthropicAgent(config)
        else:
            print(f"Unknown agent type: {agent_type}")
            return
        
        self.agents[name] = agent
        print(f"Registered AI agent: {name} ({agent_type})")
    
    def register_agent(self, name: str, agent: AIAgent):
        """Register a custom AI agent."""
        self.agents[name] = agent
        print(f"Registered custom AI agent: {name}")
    
    def set_active_agent(self, name: str) -> bool:
        """Set the active AI agent."""
        if name in self.agents:
            self.active_agent = self.agents[name]
            print(f"Active AI agent set to: {name}")
            return True
        else:
            print(f"Agent '{name}' not found")
            return False
    
    def get_active_agent(self) -> Optional[AIAgent]:
        """Get the currently active AI agent."""
        return self.active_agent
    
    def list_agents(self) -> Dict[str, str]:
        """List all registered agents."""
        return {name: agent.name for name, agent in self.agents.items()}
    
    def has_active_agent(self) -> bool:
        """Check if there's an active AI agent."""
        return self.active_agent is not None and self.active_agent.enabled
