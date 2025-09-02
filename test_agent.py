"""
Minimal testing script for the modular Agent runtime.
Run this to quickly verify the agent works correctly.
"""

from agent import Agent
from tools import get_current_time, get_current_date


def test_basic_functionality():
    """Test basic agent functionality."""
    print("=== Testing Basic Functionality ===")
    
    # Create agent (tools are automatically loaded from tools.py)
    agent = Agent()
    
    # Test cases
    test_cases = [
        ("What time is it?", "time"),
        ("Tell me the date", "date"),
        ("Hello there", "default"),
        ("Show me the current time", "time"),
        ("What's today's date?", "date"),
        ("How are you?", "default"),
        ("What's the datetime?", "datetime"),
        ("Give me timestamp", "timestamp")
    ]
    
    passed = 0
    total = len(test_cases)
    
    for user_input, expected_type in test_cases:
        response = agent.handle(user_input)
        
        # Check if response contains expected content
        if expected_type == "time" and ("time is:" in response.lower() or "using get_time:" in response.lower()):
            print(f"✓ PASS: '{user_input}' -> Got time response")
            passed += 1
        elif expected_type == "date" and ("date is:" in response.lower() or "using get_date:" in response.lower()):
            print(f"✓ PASS: '{user_input}' -> Got date response")
            passed += 1
        elif expected_type == "datetime" and ("datetime:" in response.lower() or "using get_datetime:" in response.lower()):
            print(f"✓ PASS: '{user_input}' -> Got datetime response")
            passed += 1
        elif expected_type == "timestamp" and ("timestamp:" in response.lower() or "using get_timestamp:" in response.lower()):
            print(f"✓ PASS: '{user_input}' -> Got timestamp response")
            passed += 1
        elif expected_type == "default" and ("simple agent" in response.lower() or "mock ai response" in response.lower()):
            print(f"✓ PASS: '{user_input}' -> Got default response")
            passed += 1
        else:
            print(f"✗ FAIL: '{user_input}' -> Unexpected response: {response}")
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    return passed == total


def test_tool_registration():
    """Test tool registration functionality."""
    print("\n=== Testing Tool Registration ===")
    
    agent = Agent()
    
    # Test listing tools (tools are auto-loaded from tools.py)
    tool_list = agent.list_tools()
    if "get_time" in tool_list and "Gets the current time" in tool_list:
        print("✓ PASS: Tool auto-loading works")
        
        # Test listing AI agents
        ai_list = agent.list_ai_agents()
        if "mock" in ai_list and "Mock AI Agent" in ai_list:
            print("✓ PASS: AI agent listing works")
            return True
        else:
            print("✗ FAIL: AI agent listing doesn't show expected content")
            return False
    else:
        print("✗ FAIL: Tool auto-loading doesn't show expected content")
        return False


def test_error_handling():
    """Test error handling."""
    print("\n=== Testing Error Handling ===")
    
    agent = Agent()
    
    # Test handling empty input
    response = agent.handle("")
    if response:  # Should return default response
        print("✓ PASS: Empty input handled gracefully")
    else:
        print("✗ FAIL: Empty input not handled")
        return False
    
    # Test handling None input
    try:
        response = agent.handle(None)
        print("✗ FAIL: None input should raise an error")
        return False
    except AttributeError:
        print("✓ PASS: None input properly raises error")
    
    return True


def test_ai_agent_switching():
    """Test AI agent switching functionality."""
    print("\n=== Testing AI Agent Switching ===")
    
    agent = Agent()
    
    # Test switching to mock agent
    if agent.set_ai_agent("mock"):
        print("✓ PASS: Successfully switched to mock agent")
        
        # Test that AI agent is now active
        response = agent.handle("Hello there")
        if "Mock AI Response" in response:
            print("✓ PASS: Mock AI agent is responding")
            return True
        else:
            print("✗ FAIL: Mock AI agent not responding correctly")
            return False
    else:
        print("✗ FAIL: Failed to switch to mock agent")
        return False


def run_quick_demo():
    """Run a quick demo of the agent."""
    print("\n=== Quick Demo ===")
    
    agent = Agent()
    
    demo_inputs = [
        "What time is it?",
        "What's the date today?",
        "Hello!",
        "What's the current datetime?",
        "Give me a timestamp"
    ]
    
    for inp in demo_inputs:
        response = agent.handle(inp)
        print(f"User: {inp}")
        print(f"Agent: {response}\n")


if __name__ == "__main__":
    print("Running Modular Agent Tests...\n")
    
    # Run all tests
    test1 = test_basic_functionality()
    test2 = test_tool_registration()
    test3 = test_error_handling()
    test4 = test_ai_agent_switching()
    
    print(f"\n=== Final Results ===")
    print(f"Basic Functionality: {'PASS' if test1 else 'FAIL'}")
    print(f"Tool Registration: {'PASS' if test2 else 'FAIL'}")
    print(f"Error Handling: {'PASS' if test3 else 'FAIL'}")
    print(f"AI Agent Switching: {'PASS' if test4 else 'FAIL'}")
    
    if all([test1, test2, test3, test4]):
        print("\n🎉 All tests passed! The modular agent is working correctly.")
        run_quick_demo()
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
