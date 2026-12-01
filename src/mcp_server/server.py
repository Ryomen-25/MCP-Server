from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP
from mcp_server.db import (
    get_all_tasks,
    save_task,
    update_task_status_in_db
)


mcp = FastMCP("MCP Server ACL")

@mcp.tool(name="create_task", description="tool with purpose of creating new tasks")
def create_task(title:str, priority:str="medium", description:str="") -> dict:
    """
    this function creates new tasks in our database
    
    """
    task_id = str(uuid4())
    status = "to do"
    
    task = {"task_id": task_id, "title": title, 
            "description": description, 
            "status": status, 
            "priority":priority}
    
    save_task(task)
    
    return task

#@mcp.tool(name="", description="")


#@mcp.tool(name="", description="")

if __name__ == '__main__':
    mcp.run(transport="http", port=8000)
    #create_task(title="this is second task", description="this is a test")
    