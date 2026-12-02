import asyncio
from uuid import uuid4
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

mcp_adapter = MCPAdapter("http://127.0.0.1:8000/mcp")
llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
)

async def main():
    
    async with mcp_adapter:
        tools = await mcp_adapter.list_tools()
        
        agent = create_agent(
            model=llm,
            tools = tools,
            system_prompt="""
            You are Jarvis, a helpful task management assistant.
            Use available MCP tools to manage tasks.
            Never claim an action succeeded unless confirmed by a tool.
            """,
            checkpointer=InMemorySaver()
            
        )
        
        config = {
            "configurable":{
            "thread_id": str(uuid4())
             }
            }
        
        human_question = "Get ready for the work"
        
        while True:
            
            human_question = input("You: ")

            if human_question.lower() == "q":
                break
            
            print("Agent response:\n")
            result = await agent.ainvoke(
                {
                    "messages": [
                        HumanMessage(content=human_question)
                    ]
                },
                config=config
            )

            print("Jarvis:", result["messages"][-1].content)

            
            
if __name__ == '__main__':
    asyncio.run(main())