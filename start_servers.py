#!/usr/bin/env python3
"""
Script to start both MCP servers
"""

import subprocess
import time
import sys
import os

def start_weather_server():
    """Start the weather server"""
    print("Starting Weather Server...")
    weather_process = subprocess.Popen(
        [sys.executable, "server/weather.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    print(f"Weather server started with PID: {weather_process.pid}")
    return weather_process

def start_math_server():
    """Start the math server (this will be handled by the client)"""
    print("Math server will be started by the client when needed")
    return None

def main():
    """Start both servers"""
    print("=== Starting MCP Servers ===\n")
    
    # Start weather server
    weather_process = start_weather_server()
    
    # Wait a moment for server to start
    print("Waiting for servers to start...")
    time.sleep(3)
    
    print("\n=== Servers Started ===")
    print("Weather server is running on http://localhost:8000")
    print("Math server will be started by the client")
    print("\nYou can now run the client with: python client/client.py")
    print("Press Ctrl+C to stop the servers")
    
    try:
        # Keep the script running
        weather_process.wait()
    except KeyboardInterrupt:
        print("\nStopping servers...")
        weather_process.terminate()
        weather_process.wait()
        print("Servers stopped")

if __name__ == "__main__":
    main() 