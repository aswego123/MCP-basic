from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()

import asyncio
import os

async def main():
    # Set up the Gemini API key
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        print("Warning: GEMINI_API_KEY not found in environment variables")
        print("Please set GEMINI_API_KEY in your .env file")
        return
    
    os.environ["GOOGLE_API_KEY"] = gemini_key
    
    # Use absolute paths for reliability
    python_path = r"C:\Users\Administrator\AppData\Local\Microsoft\WindowsApps\python.exe"
    mathserver_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'server', 'mathserver.py'))
    
    # Configure MCP client
    client = MultiServerMCPClient({
        "math": {
            "command": python_path,
            "args": [mathserver_path],
            "transport": "stdio",
        },
        "weather": {
            "url": "http://localhost:8000/mcp",
            "transport": "streamable_http",
        }
    })

    try:
        # Get tools from MCP servers
        print("Connecting to MCP servers...")
        tools = await client.get_tools()
        print(f"Available tools: {[tool.name for tool in tools]}")
        
        # Set up the model - using the correct Gemini model name
        model = ChatGoogleGenerativeAI(model="gemini-1.5-pro")
        
        # Create the agent
        agent = create_react_agent(model, tools)
        
        # Test math query
        print("\nTesting math query...")
        math_response = await agent.ainvoke({
            "messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]
        })
        print("Math response:", math_response['messages'][-1].content)
        
        # Test weather query
        print("\nTesting weather query...")
        weather_response = await agent.ainvoke({
            "messages": [{"role": "user", "content": "what is the weather in California?"}]
        })
        print("Weather response:", weather_response['messages'][-1].content)
        
    except Exception as e:
        print(f"Error during execution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
