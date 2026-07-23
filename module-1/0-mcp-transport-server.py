#%%
# mcp transport client setup

from fastmcp import Client
from fastmcp.client.transports import StdioTransport, StreamableHttpTransport
import asyncio

# %%
# connects python code to server via STDIO/STDOUT
stdio_transport = StdioTransport(
    command = "npx",
    args = ["-y", "@upstash/context7-mcp"]
)

#%%
#connect client to a server via stdio transport object

stdio_client = Client(stdio_transport)
# %%
# async context manager

async with stdio_client as client:
        # list available tools
        tools = await client.list_tools()

print(f"Number of tools: {len(tools)}")

print(f"First tool: {tools[0].name}")

print(f"Second tool: {tools[1].name}")

print(f"Description: {tools[0].description}")

print(f"Input schema: {tools[0].inputSchema}")
# %%
# http transport
http_transport = StreamableHttpTransport(url = "https://mcp.context7.com/mcp")

http_client = Client(http_transport)

#%%
#
async with http_client as client:
        # list available tools
        tools = await client.list_tools()
        # find library id
        response = await client.call_tool(
            "resolve-library-id",
            {"query": "fastmcp", "libraryName": "fastmcp"}
        )
        # # get documentation
        docs = await client.call_tool("query-docs", {
                "query": "documentation for fastmcp",
                "context7CompatibleLibraryID":"/punkpeye/fastmcp",
                "tokens": 5000
        })

print(f"Number of tools: {len(tools)}")

print(f"Docs: {docs}")

print(f"Libs: {response}")


# %%
async with stdio_client as client:
        # list available tools
        response_sk = await client.call_tool(
            "resolve-library-id",
            {"query": "I want to get scikit-learn id", "libraryName": "scikit-learn"}
        )
# %%
async with stdio_client as client:
        response_sk_doc = await client.call_tool(
            "query-docs",
            {"query": "documentation for scikit-learn", "context7CompatibleLibraryID": "/websites/scikit-learn_stable"}
        )

print(response_sk_doc.content[0])
# %%
