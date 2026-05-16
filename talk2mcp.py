import os
import asyncio
from google import genai
from google.genai import types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from tools.logger import log_event
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_PROMPT = open(
    "prompts/system_prompt.txt"
).read()

async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["keynote_mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            log_event("MCP Server Connected")

            function_declarations = []
            for tool in tools.tools:
                function_declarations.append(
                    types.FunctionDeclaration(
                        name=tool.name,
                        description=tool.description,
                        parameters=tool.inputSchema
                    )
                )

            gemini_tool = types.Tool(function_declarations=function_declarations)

            user_prompt = input("\nUSER PROMPT: ")
            log_event(f"User Prompt: {user_prompt}")

            response = client.models.generate_content(
                model="gemini-2.5-pro",
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    tools=[gemini_tool],
                    temperature=0.0
                )
            )

            if response.function_calls:
                for function_call in response.function_calls:
                    log_event(f"Tool Called: {function_call.name}")
                    
                    # Convert arguments if necessary
                    args = function_call.args
                    if not isinstance(args, dict) and hasattr(args, "__dict__"):
                        args = args.__dict__
                        
                    log_event(f"Arguments: {args}")

                    result = await session.call_tool(
                        function_call.name,
                        args
                    )

                    log_event(f"Tool Result: {result.content}")

                    print("\n===================")
                    print("TOOL EXECUTED")
                    print(f"Tool: {function_call.name}")
                    print("===================\n")

if __name__ == "__main__":
    asyncio.run(main())
