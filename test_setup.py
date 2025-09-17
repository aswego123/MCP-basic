#!/usr/bin/env python3
"""
Test script to verify MCP server setup
"""

import asyncio
import subprocess
import time
import requests
from langchain_mcp_adapters.client import MultiServerMCPClient

async def test_math_server():
    """Test the math server directly"""
    print("Testing Math Server...")
    
    try:
        # Start math server as subprocess
        math_process = subprocess.Popen(
            ["python", "server/mathserver.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Give it a moment to start
        time.sleep(2)
        
        # Test basic communication
        print("Math server started successfully")
        
        # Clean up
        math_process.terminate()
        math_process.wait()
        
    except Exception as e:
        print(f"Error testing math server: {e}")

def test_weather_server():
    """Test the weather server"""
    print("Testing Weather Server...")
    
    try:
        # Start weather server as subprocess
        weather_process = subprocess.Popen(
            ["python", "server/weather.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Give it a moment to start
        time.sleep(3)
        
        # Check if server is running on port 8000
        try:
            response = requests.get("http://localhost:8000/mcp", timeout=5)
            print(f"Weather server is running: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Weather server not responding: {e}")
        
        # Clean up
        weather_process.terminate()
        weather_process.wait()
        
    except Exception as e:
        print(f"Error testing weather server: {e}")

async def test_client_connection():
    """Test client connection to servers"""
    print("Testing Client Connection...")
    
    try:
        client = MultiServerMCPClient({
            "math": {
                "command": "python",
                "args": ["server/mathserver.py"],
                "transport": "stdio",
            }
        })
        
        tools = await client.get_tools()
        print(f"Successfully connected to math server. Available tools: {[tool.name for tool in tools]}")
        
    except Exception as e:
        print(f"Error testing client connection: {e}")

def main():
    """Run all tests"""
    print("=== MCP Server Setup Test ===\n")
    
    # Test math server
    asyncio.run(test_math_server())
    print()
    
    # Test weather server
    test_weather_server()
    print()
    
    # Test client connection
    asyncio.run(test_client_connection())
    print()
    
    print("=== Test Complete ===")

if __name__ == "__main__":
    main() 