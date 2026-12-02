from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP
from mcp_server.db import (
    get_all_tasks,
    save_task,
    update_task_status_in_db
)


mcp = FastMCP("MCP Server Jarvis")

@mcp.tool(name="create_task", description="tool with purpose of creating new tasks")
def create_task(title:str, priority:str="medium", description:str="") -> dict:
    """
    this function creates new tasks in our database
    
    """
    task_id = str(uuid4())
    status = "todo"
    
    task = {"task_id": task_id, "title": title, 
            "description": description, 
            "status": status, 
            "priority":priority}
    
    save_task(task)
    
    return task

@mcp.tool(name="list_tasks", description="this tool provide all the list of tasks on our database")
def list_tasks() -> list[dict]:
    """
    This function return all the tasks in our database
    """
    return get_all_tasks()
    

@mcp.tool(name="update_task_status", description="this tool will update a task status based on its id")
def update_task_status(task_id:str, status:Literal["todo", "in progress", "done"]) -> dict:
    """
    This function will update status of a specific task based on its id  
    """
    
    return update_task_status_in_db(task_id, status)
    
    

    

if __name__ == '__main__':
    mcp.run(transport="http", port=8000)
    #create_task(title="this is second task", description="this is a test")
    