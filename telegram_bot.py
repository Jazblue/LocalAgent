
import asyncio
import json
import os
import requests

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters
)

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


import sys

PYTHON = sys.executable
SERVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server.py")

LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "qwen3.5-4b"

ALLOWED_TOOLS = {
    "web_search",
    "read_webpage",
    "reddit_tech_radar"
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I'm Jase's AI assistant. I'm online and ready!"
    )


async def ask_qwen(messages, tools):
    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": tools,
        "tool_choice": "auto",
        "temperature": 0.2
    }

    response = await asyncio.to_thread(
        requests.post,
        LM_STUDIO_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    await update.message.reply_text("Working on that...")

    server_params = StdioServerParameters(
        command=PYTHON,
        args=[SERVER]
    )

    try:

        async with stdio_client(server_params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                mcp_result = await session.list_tools()

                available_tools = [
                    tool for tool in mcp_result.tools
                    if tool.name in ALLOWED_TOOLS
                ]

                qwen_tools = []

                for tool in available_tools:
                    qwen_tools.append({
                        "type": "function",
                        "function": {
                            "name": tool.name,
                            "description": tool.description or "",
                            "parameters": tool.inputSchema
                        }
                    })

                messages = [
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful IT research assistant. "
                            "Use web search tools when the user asks for "
                            "current information. After receiving tool "
                            "results, answer the user directly. Do not "
                            "repeat the same tool call unnecessarily."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ]

                for attempt in range(3):

                    answer = await ask_qwen(messages, qwen_tools)

                    print("QWEN RESPONSE:")
                    print(json.dumps(answer, indent=2))

                    tool_calls = answer.get("tool_calls")

                    if not tool_calls:

                        final_answer = answer.get("content")

                        if not final_answer:
                            final_answer = "I couldn't produce a response."

                        await update.message.reply_text(
                            final_answer[:4000]
                        )
                        return

                    messages.append({
                        "role": "assistant",
                        "content": answer.get("content") or "",
                        "tool_calls": tool_calls
                    })

                    for call in tool_calls:

                        tool_name = call["function"]["name"]

                        arguments = json.loads(
                            call["function"]["arguments"]
                        )

                        if tool_name not in ALLOWED_TOOLS:

                            tool_output = "This tool is not permitted."

                        else:

                            print(f"Running MCP tool: {tool_name}")
                            print(f"Arguments: {arguments}")

                            result = await session.call_tool(
                                tool_name,
                                arguments
                            )

                            tool_output = "\n".join(
                                item.text
                                for item in result.content
                                if hasattr(item, "text")
                            )

                            if result.isError:
                                tool_output = "The MCP tool returned an error: " + tool_output

                            if not tool_output:
                                tool_output = "The tool returned no text."

                        messages.append({
                            "role": "tool",
                            "tool_call_id": call["id"],
                            "content": tool_output
                        })

                await update.message.reply_text(
                    "I've reached the tool-call limit. Please try a more focused question."
                )

    except Exception as error:

        print("ASSISTANT ERROR:", repr(error))

        await update.message.reply_text(
            "Sorry, something went wrong. Check the Telegram bot's PowerShell window."
        )


def main():

    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set.")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("Jase AI Telegram bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
