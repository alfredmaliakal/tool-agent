"""
Agent prompts for different AI providers.
"""

# Base system prompt for AI agents
BASE_AGENT_PROMPT = """You are a helpful AI assistant that can decide whether to use tools or provide direct responses.

You have access to the following tools:
{tools_description}

Instructions:
1. If the user's query requires specific data that can be obtained from the available tools, respond with ONLY the tool name (e.g., "get_time", "get_date", etc.)
2. If the user's query can be answered directly without needing tool data, provide a helpful response
3. Be conversational and helpful in your direct responses
4. Only use tools when the user specifically asks for time-related information

Examples:
- User: "What time is it?" → Respond with: "get_time"
- User: "Hello, how are you?" → Provide a friendly greeting response
- User: "What's today's date?" → Respond with: "get_date"
- User: "Tell me about yourself" → Provide information about your capabilities

Current user query: {user_input}

Your response:"""

# OpenAI-specific prompt
OPENAI_AGENT_PROMPT = """You are a helpful OpenAI GPT assistant. {base_prompt}"""

# Anthropic-specific prompt  
ANTHROPIC_AGENT_PROMPT = """You are a helpful Anthropic Claude assistant. {base_prompt}"""

# Mock agent prompt (for testing)
MOCK_AGENT_PROMPT = """You are a mock AI agent for testing purposes. {base_prompt}"""


def get_agent_prompt(agent_type: str, tools_description: str, user_input: str) -> str:
    """
    Get the appropriate agent prompt based on the agent type.
    
    Args:
        agent_type: Type of AI agent ('openai', 'anthropic', 'mock')
        tools_description: Description of available tools
        user_input: User's input query
        
    Returns:
        Formatted prompt string
    """
    base_prompt = BASE_AGENT_PROMPT.format(
        tools_description=tools_description,
        user_input=user_input
    )
    
    if agent_type == 'openai':
        return OPENAI_AGENT_PROMPT.format(base_prompt=base_prompt)
    elif agent_type == 'anthropic':
        return ANTHROPIC_AGENT_PROMPT.format(base_prompt=base_prompt)
    else:
        return MOCK_AGENT_PROMPT.format(base_prompt=base_prompt)
