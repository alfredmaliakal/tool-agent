# Modular Agent Runtime

A sophisticated agent runtime system that demonstrates modular architecture with AI/LLM integration capabilities. This system allows you to build intelligent agents that can decide between using tools or providing direct responses based on user input.

## 📋 Table of Contents

- [Features](#-features)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Architecture](#️-architecture)
- [Usage Guide](#-usage-guide)
- [Configuration](#-configuration)
- [Adding Custom Tools](#-adding-custom-tools)
- [Adding Custom AI Agents](#-adding-custom-ai-agents)
- [Testing](#-testing)
- [API Reference](#-api-reference)
- [Examples](#-examples)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

- **🤖 AI/LLM Integration**: Support for OpenAI, Anthropic, and custom AI agents
- **🔧 Dynamic Tool Registration**: Easy tool registration via decorators or methods
- **🧠 Intelligent Reasoning**: AI agents decide between tool calls and direct responses
- **📝 Prompt-Based System**: Configurable prompts for different AI providers
- **🔄 Fallback System**: Keyword matching when AI agents are unavailable
- **⚙️ Modular Design**: Clean separation of concerns for easy maintenance
- **🎯 Extensible**: Easy to add new tools, AI agents, and functionality
- **🧪 Well Tested**: Comprehensive test suite included

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- No external dependencies required (uses only standard library)

### Setup

1. **Clone or download the project files**
2. **Navigate to the project directory**
3. **Run the agent** (no installation required):

```bash
python agent.py
```

## 🏃‍♂️ Quick Start

### Basic Usage

```python
from agent import Agent

# Create an agent instance
agent = Agent()

# Ask the agent a question
response = agent.handle("What time is it?")
print(response)  # Output: "The current time is: 14:30:25"

# Ask for a direct response
response = agent.handle("Hello, how are you?")
print(response)  # Output: "Hello! I'm a mock AI agent. How can I assist you today?"
```

### Interactive Mode

```bash
python agent.py
```

This starts an interactive session where you can:
- Ask questions directly
- Switch between AI agents
- List available tools and agents
- Test different scenarios

## 🏗️ Architecture

The system is built with a modular architecture:

### Core Components

```
├── agent.py              # Main Agent class with intelligent reasoning
├── tool_decorator.py     # Tool decorator and Tool class definitions
├── tools.py              # Dictionary-based tool management
├── ai_config.py          # AI/LLM configuration system
├── agent_prompts.py      # Prompt templates for AI agents
├── ai_config.json        # Configuration file for AI agents
├── test_agent.py         # Comprehensive test suite
├── demo_enhanced_agent.py # Demonstration script
└── README.md             # This documentation
```

### Key Classes

- **`Agent`**: Main agent class that handles user input and coordinates between AI agents and tools
- **`AIAgent`**: Abstract base class for AI agents (OpenAI, Anthropic, Mock)
- **`Tool`**: Represents a callable tool with metadata
- **`AIConfigManager`**: Manages AI agent configurations and registration

## 📖 Usage Guide

### 1. Basic Agent Operations

```python
from agent import Agent

# Initialize agent
agent = Agent()

# Handle user input
response = agent.handle("What's today's date?")
print(response)

# List available tools
print(agent.list_tools())

# List available AI agents
print(agent.list_ai_agents())
```

### 2. AI Agent Management

```python
# Switch to a different AI agent
agent.set_ai_agent("openai")  # or "anthropic", "mock"

# Check current agent
current_agent = agent.ai_manager.get_active_agent()
print(f"Current agent: {current_agent.name}")
```

### 3. Tool Operations

```python
# Tools are automatically loaded from tools.py
# You can also register custom tools:

from tool_decorator import tool

@tool("custom_tool", "Description of custom tool")
def my_custom_tool():
    return "Custom tool result"

# Register the tool
agent.register_tool(my_custom_tool)
```

### 4. Interactive Commands

When running in interactive mode (`python agent.py`), you can use these commands:

- `switch <agent_name>` - Switch to a different AI agent
- `list agents` - List all available AI agents
- `list tools` - List all available tools
- `quit` or `exit` - Exit the program

## ⚙️ Configuration

### AI Agent Configuration

The system uses `ai_config.json` to configure AI agents:

```json
{
  "active_agent": "mock",
  "agents": {
    "mock": {
      "type": "mock",
      "name": "Mock AI Agent",
      "enabled": true,
      "model": "mock-v1"
    },
    "openai": {
      "type": "openai",
      "name": "OpenAI GPT Agent",
      "enabled": false,
      "model": "gpt-3.5-turbo",
      "api_key": "your-openai-api-key-here"
    },
    "anthropic": {
      "type": "anthropic",
      "name": "Anthropic Claude Agent",
      "enabled": false,
      "model": "claude-3-sonnet",
      "api_key": "your-anthropic-api-key-here"
    }
  }
}
```

### Configuration Options

- **`active_agent`**: The default AI agent to use
- **`type`**: Agent type (mock, openai, anthropic)
- **`name`**: Display name for the agent
- **`enabled`**: Whether the agent is enabled
- **`model`**: AI model to use (for real AI agents)
- **`api_key`**: API key for real AI services

## 🔧 Adding Custom Tools

### Method 1: Using the @tool Decorator

```python
# In tools.py
from tool_decorator import tool
import random

@tool("random_number", "Generates a random number between 1 and 100")
def get_random_number():
    return str(random.randint(1, 100))

# Add to TOOLS_DICT
TOOLS_DICT["random_number"] = get_random_number
```

### Method 2: Programmatic Registration

```python
from agent import Agent
from tool_decorator import tool

@tool("weather", "Gets weather information")
def get_weather():
    return "Sunny, 72°F"

# Register with agent
agent = Agent()
agent.register_tool(get_weather)
```

### Tool Requirements

- Must be decorated with `@tool(name, description)`
- Should return a string
- Can accept parameters if needed
- Should handle errors gracefully

## 🤖 Adding Custom AI Agents

### 1. Create the Agent Class

```python
# In ai_config.py
class CustomAIAgent(AIAgent):
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        # Custom initialization
    
    def generate_response(self, user_input: str, available_tools: Dict[str, Any]) -> str:
        # Implement response generation logic
        return "Custom AI response"
    
    def should_use_tool(self, user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]:
        # Implement tool selection logic
        return False, ""
```

### 2. Register the Agent

```python
# In AIConfigManager.register_agent_from_config()
elif agent_type == 'custom':
    agent = CustomAIAgent(config)
```

### 3. Add Configuration

```json
{
  "agents": {
    "custom": {
      "type": "custom",
      "name": "Custom AI Agent",
      "enabled": true,
      "model": "custom-v1"
    }
  }
}
```

## 🧪 Testing

### Run All Tests

```bash
python test_agent.py
```

### Run Specific Tests

```bash
# Test basic functionality
python -c "from test_agent import test_basic_functionality; test_basic_functionality()"

# Test AI agent switching
python -c "from test_agent import test_ai_agent_switching; test_ai_agent_switching()"
```

### Test Coverage

The test suite covers:
- ✅ Basic functionality (tool calls and responses)
- ✅ Tool registration and listing
- ✅ Error handling
- ✅ AI agent switching
- ✅ Keyword fallback system
- ✅ Direct response generation

### Demo Script

```bash
python demo_enhanced_agent.py
```

This runs a comprehensive demonstration of all features.

## 📚 API Reference

### Agent Class

#### `Agent(config_file: str = "ai_config.json")`
Initialize a new agent instance.

#### `handle(user_input: str) -> str`
Process user input and return a response.

#### `list_tools() -> str`
Return a formatted list of available tools.

#### `list_ai_agents() -> str`
Return a formatted list of available AI agents.

#### `set_ai_agent(agent_name: str) -> bool`
Switch to a different AI agent.

#### `register_tool(func: Callable)`
Register a new tool with the agent.

### Tool Decorator

#### `@tool(name: str, description: str, parameters: Optional[Dict] = None)`
Decorator to register a function as a tool.

### AI Agent Classes

#### `AIAgent` (Abstract Base Class)
- `generate_response(user_input: str, available_tools: Dict[str, Any]) -> str`
- `should_use_tool(user_input: str, available_tools: Dict[str, Any]) -> tuple[bool, str]`

#### `MockAIAgent`
Mock AI agent for testing and development.

#### `OpenAIAgent`
OpenAI GPT agent implementation.

#### `AnthropicAgent`
Anthropic Claude agent implementation.

## 💡 Examples

### Example 1: Time Queries

```python
from agent import Agent

agent = Agent()

# These will call tools
print(agent.handle("What time is it?"))        # Uses get_time tool
print(agent.handle("What's today's date?"))    # Uses get_date tool
print(agent.handle("Show me the datetime"))    # Uses get_datetime tool
```

### Example 2: Direct Responses

```python
# These will generate direct responses
print(agent.handle("Hello there!"))            # Greeting response
print(agent.handle("How are you?"))            # Well-being response
print(agent.handle("What can you do?"))        # Capabilities response
print(agent.handle("Thank you!"))              # Thank you response
```

### Example 3: AI Agent Switching

```python
# Switch between different AI agents
agent.set_ai_agent("mock")
print(agent.handle("Hello!"))  # Mock agent response

agent.set_ai_agent("openai")
print(agent.handle("Hello!"))  # OpenAI agent response (if configured)
```

### Example 4: Custom Tool

```python
from tool_decorator import tool

@tool("joke", "Tells a random joke")
def tell_joke():
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!"
    ]
    import random
    return random.choice(jokes)

agent.register_tool(tell_joke)
print(agent.handle("Tell me a joke"))
```

## 🎯 Reasoning Logic

The agent uses a sophisticated two-tier reasoning system:

### 1. AI/LLM Mode (Primary)
When an AI agent is active and configured:
- AI agent analyzes user input using prompts
- Decides whether to use a tool or provide direct response
- Uses tool descriptions to make informed decisions
- Provides contextual, intelligent responses

### 2. Keyword Fallback Mode (Secondary)
When no AI agent is available:
- Uses keyword matching for tool selection
- Provides basic direct responses
- Ensures system always works even without AI

### Tool Selection Criteria

Tools are selected based on:
- **Time queries**: "time", "current time", "what time"
- **Date queries**: "date", "today's date", "current date"
- **DateTime queries**: "datetime", "date and time"
- **Timestamp queries**: "timestamp", "unix timestamp"

## 🔮 Future Extensions

The modular design makes it easy to extend:

### Planned Features
- [ ] Real OpenAI/Anthropic API integration
- [ ] Conversation memory and context
- [ ] More sophisticated tool selection
- [ ] Web interface
- [ ] Plugin system for tools
- [ ] Multi-language support

### Integration Possibilities
- **LangChain**: Integrate with LangChain framework
- **Streamlit**: Create web interface
- **FastAPI**: Build REST API
- **Docker**: Containerize the application
- **CI/CD**: Automated testing and deployment

## 🤝 Contributing

We welcome contributions! Here's how to get started:

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

### Code Style

- Follow PEP 8 guidelines
- Add type hints where appropriate
- Include docstrings for new functions
- Write tests for new features

### Reporting Issues

When reporting issues, please include:
- Python version
- Steps to reproduce
- Expected vs actual behavior
- Error messages (if any)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Inspired by modern AI agent frameworks
- Built with Python's standard library
- Designed for educational and development purposes

---

**Happy coding! 🚀**

For questions or support, please open an issue or start a discussion.
