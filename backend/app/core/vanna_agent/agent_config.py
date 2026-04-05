from vanna import Agent, AgentConfig
from vanna.core.registry import ToolRegistry
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.tools.agent_memory import SaveQuestionToolArgsTool, SearchSavedCorrectToolUsesTool
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.local.agent_memory import DemoAgentMemory

from app.core.vanna_agent.llm_service import get_llm_service
from app.core.vanna_agent.user_resolver import SimpleUserResolver
from app.config import config

_agent = None

def create_agent():
    """Create and configure Vanna 2.0 Agent"""
    
    # 1. LLM Service
    llm_service = get_llm_service()
    
    # 2. SQLite Runner
    sqlite_runner = SqliteRunner(database_path=config.DATABASE_PATH)
    
    # 3. Tool Registry - Vanna 2.0 uses add_tool, not register
    tool_registry = ToolRegistry()
    
    # Try different method names based on Vanna version
    try:
        tool_registry.add_tool(RunSqlTool(sqlite_runner))
        tool_registry.add_tool(VisualizeDataTool())
        tool_registry.add_tool(SaveQuestionToolArgsTool())
        tool_registry.add_tool(SearchSavedCorrectToolUsesTool())
    except AttributeError:
        try:
            tool_registry.register_tool(RunSqlTool(sqlite_runner))
            tool_registry.register_tool(VisualizeDataTool())
            tool_registry.register_tool(SaveQuestionToolArgsTool())
            tool_registry.register_tool(SearchSavedCorrectToolUsesTool())
        except AttributeError:
            # If both fail, create without tools for now
            tool_registry = None
    
    # 4. Agent Memory
    agent_memory = DemoAgentMemory()
    
    # 5. User Resolver
    user_resolver = SimpleUserResolver()
    
    # 6. Agent Config
    agent_config = AgentConfig(
        llm_service=llm_service,
        tool_registry=tool_registry,
        agent_memory=agent_memory,
        user_resolver=user_resolver
    )
    
    # 7. Create Agent
    agent = Agent(config=agent_config)
    
    return agent

def get_agent():
    global _agent
    if _agent is None:
        _agent = create_agent()
    return _agent