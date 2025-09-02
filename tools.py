"""
Example tools for the Agent runtime.
Tools are stored as a dictionary for easy management and registration.
"""

import datetime
from typing import Dict, Any
from tool_decorator import tool


# Dictionary to store all available tools
TOOLS_DICT: Dict[str, Any] = {}


@tool("get_time", "Gets the current time in HH:MM:SS format")
def get_current_time():
    """Get the current time."""
    return datetime.datetime.now().strftime("%H:%M:%S")


@tool("get_date", "Gets the current date in YYYY-MM-DD format")
def get_current_date():
    """Get the current date."""
    return datetime.datetime.now().strftime("%Y-%m-%d")


@tool("get_datetime", "Gets the current date and time")
def get_current_datetime():
    """Get the current date and time."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool("get_timestamp", "Gets the current Unix timestamp")
def get_timestamp():
    """Get the current Unix timestamp."""
    return str(int(datetime.datetime.now().timestamp()))

@tool("add", "Addition functionality")
def add(a: int, b: int):
    """Add two numbers."""
    return str(a + b)


# Register tools in the dictionary
TOOLS_DICT = {
    "get_time": get_current_time,
    "get_date": get_current_date,
    "get_datetime": get_current_datetime,
    "get_timestamp": get_timestamp
}


def get_available_tools() -> Dict[str, Any]:
    """Return the dictionary of available tools."""
    return TOOLS_DICT.copy()


def register_tool_in_dict(tool_name: str, tool_func: Any):
    """Register a new tool in the tools dictionary."""
    TOOLS_DICT[tool_name] = tool_func


def get_tool_by_name(tool_name: str) -> Any:
    """Get a tool by its name from the dictionary."""
    return TOOLS_DICT.get(tool_name)
