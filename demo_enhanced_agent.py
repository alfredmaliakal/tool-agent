"""
Demonstration script showing the enhanced agent with AI prompt functionality.
"""

from agent import Agent

def demonstrate_enhanced_agent():
    """Demonstrate the enhanced agent capabilities."""
    print("=== Enhanced Agent Demonstration ===\n")
    
    # Create agent
    agent = Agent()
    
    print("✅ Enhanced Features:")
    print("1. AI agents with meaningful direct responses")
    print("2. Prompt-based tool selection for real AI agents")
    print("3. Tool description extraction and concatenation")
    print("4. Intelligent decision making between tools and direct responses\n")
    
    print("=== Testing Mock AI Agent (Enhanced Direct Responses) ===\n")
    
    # Test direct responses with mock agent
    direct_response_tests = [
        "Hello there!",
        "How are you?",
        "What can you do?",
        "Tell me about yourself",
        "Thank you for your help",
        "Goodbye!"
    ]
    
    print("Testing enhanced direct responses:")
    for test_input in direct_response_tests:
        response = agent.handle(test_input)
        print(f"Input: '{test_input}'")
        print(f"Response: {response}")
        print()
    
    print("=== Testing Tool Calls ===\n")
    
    # Test tool calls
    tool_call_tests = [
        "What time is it?",
        "What's the current date?",
        "Show me the datetime",
        "Give me a timestamp"
    ]
    
    print("Testing tool calls:")
    for test_input in tool_call_tests:
        response = agent.handle(test_input)
        print(f"Input: '{test_input}'")
        print(f"Response: {response}")
        print()
    
    print("=== Testing AI Agent Switching ===\n")
    
    # Test switching to different AI agents
    print("Available AI agents:")
    print(agent.list_ai_agents())
    print()
    
    # Test switching to OpenAI agent (will show prompt debugging)
    print("Switching to OpenAI agent (simulated):")
    if agent.set_ai_agent("openai"):
        response = agent.handle("Hello, I'm testing the OpenAI agent")
        print(f"Response: {response}")
        print()
    
    # Test switching to Anthropic agent
    print("Switching to Anthropic agent (simulated):")
    if agent.set_ai_agent("anthropic"):
        response = agent.handle("Hello, I'm testing the Claude agent")
        print(f"Response: {response}")
        print()
    
    # Switch back to mock agent
    agent.set_ai_agent("mock")
    print("Switched back to mock agent for final test.\n")
    
    print("=== Final Test: Mixed Queries ===\n")
    
    mixed_tests = [
        "Hi there!",
        "What time is it?",
        "How are you doing?",
        "What's today's date?",
        "Tell me a joke",
        "Give me the current timestamp",
        "Thank you!",
        "Goodbye!"
    ]
    
    print("Testing mixed queries (direct responses + tool calls):")
    for test_input in mixed_tests:
        response = agent.handle(test_input)
        print(f"Input: '{test_input}'")
        print(f"Response: {response}")
        print()

if __name__ == "__main__":
    demonstrate_enhanced_agent()
