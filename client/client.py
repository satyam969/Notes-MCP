import os
import asyncio
import json
from typing import Any, List
from dotenv import load_dotenv
from groq import Groq
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.sse import sse_client

# Load environment variables (GROQ_API_KEY)
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=GROQ_API_KEY)

async def run_client(server_url: str = None):
    # For remote deployment, we use SSE. For local testing, we can use stdio.
    # Here we default to SSE if server_url is provided.
    
    if server_url:
        print(f"Connecting to remote server at {server_url}...")
        async with sse_client(server_url) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                await main_loop(session)
    else:
        # Local fallback using stdio for demonstration if no URL is provided
        print("Starting local server for testing...")
        server_params = StdioServerParameters(
            command="python",
            args=["../server/server.py"]
        )
        async with stdio_client(server_params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                await main_loop(session)

async def main_loop(session: ClientSession):
    # 1. Get available tools from the MCP server
    tools = await session.list_tools()
    tools_list = [{"name": t.name, "description": t.description, "input_schema": t.input_schema} for t in tools.tools]
    
    print("\nMCP Client Started!")
    print("Available tools:", [t['name'] for t in tools_list])
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            break

        # 2. Use Groq to determine which tool to call
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": f"You are a helpful assistant. You have access to these MCP tools: {json.dumps(tools_list)}. If the user wants to perform an action related to one of these tools, respond ONLY with a JSON object containing 'tool_name' and 'arguments'. If no tool fits, respond with a helpful message."},
                {"role": "user", "content": user_input}
            ]
        )

        content = response.choices[0].message.content.strip()
        
        # 3. Parse Groq response and execute tool
        try:
            # Check if Groq replied with tool call JSON
            if "{" in content and "}" in content:
                # Basic extraction in case of markdown wrapping
                json_str = content[content.find("{"):content.rfind("}")+1]
                call_data = json.loads(json_str)
                
                tool_name = call_data.get("tool_name")
                args = call_data.get("arguments", {})

                print(f"[*] Calling tool: {tool_name} with args: {args}")
                result = await session.call_tool(tool_name, args)
                print(f"Server: {result.content[0].text}")
            else:
                print(f"Assistant: {content}")
        except Exception as e:
            print(f"Error handling request: {e}\nRaw response: {content}")

if __name__ == "__main__":
    # To run locally: python client.py
    # To run against remote: python client.py --url https://your-server.render.com/sse
    import sys
    url = sys.argv[1] if len(sys.argv) > 1 else None
    asyncio.run(run_client(url))
