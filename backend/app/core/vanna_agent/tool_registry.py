from vanna.core.registry import ToolRegistry
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.tools.agent_memory import SaveQuestionToolArgsTool, SearchSavedCorrectToolUsesTool
from vanna.integrations.sqlite import SqliteRunner

from app.config import config

def create_tool_registry():
    """Create and configure tool registry for Vanna Agent"""
    
    sqlite_runner = SqliteRunner(database_path=config.DATABASE_PATH)
    
    tool_registry = ToolRegistry()
    tool_registry.register(RunSqlTool(sqlite_runner))
    tool_registry.register(VisualizeDataTool())
    tool_registry.register(SaveQuestionToolArgsTool())
    tool_registry.register(SearchSavedCorrectToolUsesTool())
    
    return tool_registry