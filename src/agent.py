import os
import sys

# Set the working directory
WORKING_DIRECTORY = 'D:/Documente/Materiale Facultate/AN4/ASO/ASO-AI/demo-files'
os.chdir(WORKING_DIRECTORY)

from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from src.prompts import *
from src.tools import get_file_content, list_directory



SERVER_SCRIPT_PATH = 'D:/Documente/Materiale Facultate/AN4/ASO/ASO-AI/server.py'

root_agent = Agent(
    model=LiteLlm(model=f'ollama_chat/llama3.2:3b'),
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