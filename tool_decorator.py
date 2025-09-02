"""
Tool decorator and registration system for the Agent runtime.
"""

from typing import Dict, Callable, Any, Optional


class Tool:
    """Represents a tool that can be called by the agent."""
    
    def __init__(self, func: Callable, name: str, description: str, parameters: Optional[Dict] = None):
        self.func = func
        self.name = name
        self.description = description
        self.parameters = parameters or {}
    
    def call(self, *args, **kwargs):
        """Call the tool function with given arguments."""
        return self.func(*args, **kwargs)


def tool(name: str, description: str, parameters: Optional[Dict] = None):
    """
    Decorator to register a function as a tool.
    
    Usage:
        @tool("get_time", "Gets the current time")
        def get_current_time():
            return datetime.datetime.now().strftime("%H:%M:%S")
    """
    def decorator(func: Callable) -> Callable:
        # Store tool metadata on the function
        func._tool_metadata = {
            'name': name,
            'description': description,
            'parameters': parameters or {}
        }
        return func
    return decorator
