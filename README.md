# Tool Agent

> A modular Python agent runtime that combines LLM reasoning with dynamic tool execution.

Tool Agent is a lightweight, extensible AI agent framework that allows an agent to determine **when it should answer a request directly and when it should invoke a tool**.

The project separates the agent's reasoning layer, tool layer, AI-provider configuration, and prompts so that new tools and AI backends can be added without changing the core runtime.

## ✨ Features

* 🤖 **LLM-powered reasoning** — Let an AI agent determine how to handle a request
* 🔧 **Dynamic tool registration** — Add tools using a simple decorator or programmatic registration
* 🧠 **Tool-vs-response routing** — Decide whether a request requires a tool or a direct response
* 🔌 **Multiple AI backends** — Support for OpenAI, Anthropic, and a mock agent
* ⚙️ **Configuration-driven agents** — Configure active models and providers through `ai_config.json`
* 🧩 **Modular architecture** — Separate agent, tools, prompts, and configuration concerns
* 🔄 **Fallback behavior** — Keyword-based routing when an AI backend is unavailable
* 🧪 **Testable runtime** — Includes an automated test suite
* 🎯 **Extensible design** — Add new tools and AI providers without rewriting the core agent

## 🧠 How It Works

At a high level, Tool Agent follows this flow:

```text
                     User Request
                           │
                           ▼
                  ┌─────────────────┐
                  │      Agent      │
                  │                 │
                  │ Parse request   │
                  │ Reason          │
                  │ Select action   │
                  └────────┬────────┘
                           │
                ┌──────────┴──────────┐
                │                     │
                ▼                     ▼
        ┌───────────────┐     ┌───────────────┐
        │ Direct Answer │     │   Tool Call   │
        │               │     │               │
        │ LLM response  │     │ Registered    │
        │               │     │ tool          │
        └───────┬───────┘     └───────┬───────┘
                │                     │
                │                     ▼
                │              Tool Result
                │                     │
                └──────────┬──────────┘
                           ▼
                     Final Response
```

For example:

```text
User: "Hello, how are you?"
              │
              ▼
        Direct response

User: "What time is it?"
              │
              ▼
        Time-related tool
              │
              ▼
        Tool result
              │
              ▼
        Final response
```

## 🏗️ Architecture

The repository is intentionally divided into small, independent components:

```text
tool-agent/
│
├── agent.py
│   └── Main agent runtime
│
├── tool_decorator.py
│   └── Tool definition and registration
│
├── tools.py
│   └── Tool registry
│
├── ai_config.py
│   └── AI provider configuration and management
│
├── ai_config.json
│   └── Provider/model configuration
│
├── agent_prompts.py
│   └── Agent prompt templates
│
├── demo_enhanced_agent.py
│   └── Example/demo application
│
├── test_agent.py
│   └── Automated tests
│
└── README.md
```

### Core Components

| Component          | Responsibility                                     |
| ------------------ | -------------------------------------------------- |
| `Agent`            | Coordinates user requests, AI reasoning, and tools |
| `Tool`             | Represents an executable capability                |
| `tool_decorator`   | Provides a simple API for defining tools           |
| `TOOLS_DICT`       | Maintains registered tools                         |
| `AIAgent`          | Base abstraction for AI providers                  |
| `AIConfigManager`  | Manages available AI agents                        |
| `agent_prompts.py` | Centralizes reasoning prompts                      |
| `ai_config.json`   | Defines active AI providers and models             |

## 🚀 Getting Started

### Prerequisites

* Python **3.7+**
* No external dependencies are required for the current implementation.

The repository currently relies on Python's standard library for its core runtime.

### Installation

Clone the repository:

```bash
git clone https://github.com/alfredmaliakal/tool-agent.git
cd tool-agent
```

No package installation is currently required.

### Run the Agent

```bash
python agent.py
```

This starts the interactive agent environment.

## ⚡ Quick Start

The simplest way to use the runtime is to create an `Agent` and pass it a request:

```python
from agent import Agent

agent = Agent()

response = agent.handle("What time is it?")

print(response)
```

The same interface can handle requests that do not require a tool:

```python
response = agent.handle("Hello, how are you?")

print(response)
```

The agent determines the appropriate execution path.

## 🔧 Creating a Tool

Tools can be registered using the `@tool` decorator.

```python
from tool_decorator import tool

@tool(
    "random_number",
    "Generates a random number between 1 and 100"
)
def get_random_number():
    import random
    return str(random.randint(1, 100))
```

The tool can then be registered with the agent:

```python
agent.register_tool(get_random_number)
```

### Tool Contract

A tool should:

* Have a unique name
* Provide a clear description
* Return a usable result
* Handle failures gracefully
* Keep its responsibility focused

Good tool descriptions are particularly important because the agent relies on tool metadata when deciding which capability should handle a request.

## 🤖 AI Provider Architecture

The runtime separates the agent interface from the provider implementation.

Conceptually:

```text
                 ┌───────────────────┐
                 │     AI Agent      │
                 │    Interface      │
                 └─────────┬─────────┘
                           │
             ┌─────────────┼─────────────┐
             │             │             │
             ▼             ▼             ▼
        ┌─────────┐   ┌──────────┐   ┌─────────┐
        │  Mock   │   │  OpenAI  │   │Anthropic│
        │  Agent  │   │  Agent   │   │  Agent  │
        └─────────┘   └──────────┘   └─────────┘
```

This abstraction makes it possible to change the underlying AI provider without changing the rest of the application.

The repository currently defines mock, OpenAI, and Anthropic agent configurations.

## ⚙️ Configuration

AI providers are configured through:

```text
ai_config.json
```

Example structure:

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
      "model": "gpt-3.5-turbo"
    },
    "anthropic": {
      "type": "anthropic",
      "name": "Anthropic Claude Agent",
      "enabled": false,
      "model": "claude-3-sonnet"
    }
  }
}
```

**Security note:** API keys should be supplied through environment variables or a secure secrets mechanism rather than committed to source control.

## 🔄 Switching AI Agents

The runtime supports switching between configured AI agents:

```python
agent.set_ai_agent("openai")
```

You can inspect the active agent:

```python
current_agent = agent.ai_manager.get_active_agent()

print(current_agent.name)
```

Available agents can also be listed:

```python
print(agent.list_ai_agents())
```

## 🧰 Tool Management

List registered tools:

```python
print(agent.list_tools())
```

Register a tool dynamically:

```python
agent.register_tool(my_custom_tool)
```

This makes the runtime suitable for building domain-specific agents where capabilities can be added independently of the reasoning layer.

## 💻 Interactive Mode

Running:

```bash
python agent.py
```

starts an interactive session.

Supported commands include:

```text
switch <agent_name>
list agents
list tools
quit
exit
```

For example:

```text
> list tools

> list agents

> switch mock

> quit
```

## 🧪 Testing

The project includes a dedicated test suite:

```bash
python test_agent.py
```

The tests cover the core agent behavior and provide a foundation for extending the runtime as new tools and AI providers are introduced.

## 🎯 Design Principles

Tool Agent is built around several architectural principles.

### 1. Separate reasoning from execution

The AI decides **what should happen**, while tools are responsible for **actually performing an operation**.

```text
Reasoning ≠ Execution
```

This separation makes the system easier to extend and test.

### 2. Tools are first-class capabilities

A tool is more than a function. It has:

* A name
* A description
* An execution interface
* A defined responsibility

This allows the reasoning layer to treat tools as capabilities available to the agent.

### 3. Provider independence

The agent runtime should not depend on a single LLM provider.

Provider-specific behavior is isolated behind the AI agent abstraction.

### 4. Configuration over hardcoding

AI agents and their settings are defined through configuration rather than being tightly coupled to the runtime.

### 5. Extensibility

Adding a capability should primarily require adding a new tool rather than modifying the core agent.

## 🧪 Example Use Cases

The architecture can be extended toward agents for:

* Developer assistants
* Internal company knowledge tools
* Data lookup agents
* Productivity assistants
* API orchestration
* Local automation
* Customer-support workflows
* Multi-tool AI assistants

For example:

```text
User
 │
 ▼
Agent
 │
 ├── Calculator
 ├── Weather
 ├── Database
 ├── Search
 ├── File system
 └── API client
```

The agent can determine which capability is appropriate for each request.

## 🗺️ Roadmap

Potential improvements include:

* [ ] Modern LLM API integrations
* [ ] Structured tool/function calling
* [ ] Pydantic-based tool schemas
* [ ] Async tool execution
* [ ] Streaming responses
* [ ] Tool execution timeouts
* [ ] Retry and error policies
* [ ] Tool permission controls
* [ ] Conversation memory
* [ ] Persistent conversation state
* [ ] Observability and execution tracing
* [ ] Structured logging
* [ ] Plugin-based tool discovery
* [ ] MCP integration
* [ ] Dockerized runtime
* [ ] CI pipeline
* [ ] Expanded test coverage

## 📚 What This Project Demonstrates

This project explores the architectural foundations behind modern tool-using AI agents:

**LLM reasoning → capability selection → tool execution → result handling**

Rather than treating an LLM as a simple chatbot, Tool Agent models the LLM as a reasoning component that can selectively interact with external capabilities.

That separation provides a foundation for building more sophisticated agentic workflows.

## 📄 License

See the repository for licensing information.
