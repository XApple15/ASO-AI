import time
import sys
from mcp.server import FastMCP

mcp = FastMCP('System Administrator Tools')



if __name__ == '__main__':
    try:
        mcp.run(transport=stdio)
    except Exception as e:
        sys.exit(1)
