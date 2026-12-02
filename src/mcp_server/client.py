import asyncio
from fastmcp import Client

client = Client("http://127.0.0.1:8000/mcp")

async def get_tools_from_server():
    async with client:
        tools = await client.list_tools()
        
        for tool in tools:
            print(tool.name)
            
    
    return tools
            

async def create_task_using_mcp():
    async with client:
        result = await client.call_tool(
            "create_task",
            {
                "title": "task2",
                "priority": "high",
                "description": "this a test from our client",
            }
            
        )
        
        print(result.data)
        
    return result.data

async def update_task_status_from_mcp():
    async with client:
        result = await client.call_tool(
            "update_task_status",
            {
                "task_id": "d586f3a5-5abb-480b-a064-5673ac5432c6",
                "status": "in progress",
            }
            
        )
        print(result.data)
        
    return result.data

async def list_tasks_using_mcp():
    async with client:
        result = await client.call_tool(
            "list_tasks"
            
        )
        
        print(result.data)
        
    result.data
    



if __name__ == '__main__':
    
    #asyncio.run(get_tools_from_server())
    asyncio.run(list_tasks_using_mcp()) 
    #asyncio.run(update_task_status_from_mcp())
    #asyncio.run(list_tasks_using_mcp())
    #asyncio.run(create_task_using_mcp())
        