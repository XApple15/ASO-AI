import os
import sys

# Make paths container-friendly: use env vars with sensible defaults.
# Set these from .env or docker-compose when running in containers.
WORKING_DIRECTORY = os.environ.get("ADK_WORKING_DIRECTORY", "/app/demo-files")
SERVER_SCRIPT_PATH = os.environ.get("ADK_SERVER_SCRIPT_PATH", "/app/server.py")

# Ensure working directory exists (if not, create for dev convenience)
if not os.path.exists(WORKING_DIRECTORY):
    try:
        os.makedirs(WORKING_DIRECTORY, exist_ok=True)
    except Exception:
        # If cannot create, fallback to current dir
        WORKING_DIRECTORY = os.getcwd()

os.chdir(WORKING_DIRECTORY)

from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from src.prompts import *
from src.tools import get_file_content, list_directory


root_agent = Agent(
    model=LiteLlm(model=os.environ.get("ADK_MODEL", "ollama_chat/llama3.2:3b")),
    name="system_administration",
    description=(
        description
    ),
    instruction=instruction,
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command=sys.executable,
                    args=[
                        SERVER_SCRIPT_PATH,
                    ],
                ),
            ),
        ),
        get_file_content,
        list_directory,
    ],
)