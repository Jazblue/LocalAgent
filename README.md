# LocalAgent – Personal Local AI Assistant

A locally hosted AI assistant built with Python, Qwen 3.5 4B, LM Studio, Telegram and the Model Context Protocol (MCP).

LocalAgent explores how a lightweight language model can interact with external tools, perform research and automate tasks through a conversational interface.

## Project Overview

LocalAgent connects a locally hosted AI model to a Telegram bot and a collection of custom Python tools.

The project demonstrates practical experience with local AI models, Python development, tool calling, MCP integration and browser automation.

## Architecture

1. **Bionic** – used to load the Qwen model.
2. **LM Studio** – hosts the model and provides a local API endpoint.
3. **Telegram** – provides the conversational interface.
4. **Python Telegram Bot** – receives messages and manages AI conversations.
5. **MCP Server** – exposes Python tools to the AI assistant.
6. **Qwen 3.5 4B** – processes requests and decides when to use available tools.

## Features

### AI and Tool Calling
- Local Qwen 3.5 4B model.
- LM Studio API integration.
- Automatic tool selection.
- MCP client and server communication.
- Iterative tool-calling workflow.

### Research Tools
- Internet search using DuckDuckGo.
- Webpage content extraction.
- Automated browser interaction using Playwright.
- Reddit technology research across five categories.

### Python Tools
- Arithmetic calculations.
- Employee information lookup.
- Holiday balance calculations.
- Employee record management.
- Local PC resource monitoring.
- Project file listing.

### Telegram Integration
- Conversational interaction with the AI assistant.
- Telegram command handling.
- Secure token loading through an environment variable.
- Restricted list of tools available to the Telegram assistant.

## Technology Stack

- Python
- Qwen 3.5 4B
- Bionic
- LM Studio
- Telegram Bot API
- Model Context Protocol (MCP)
- FastMCP
- Playwright
- BeautifulSoup
- DuckDuckGo Search
- psutil

## Project Structure

```text
LocalAgent/
│
├── server.py
├── telegram_bot.py
├── employees.json
├── browser_test.py
├── gmail_test.py
├── test_mcp_connection.py
├── test_tool_call.py
├── .gitignore
└── README.md
```

## Learning Outcomes

This project has provided practical experience in:

- Building local AI applications.
- Connecting language models to external tools.
- Implementing MCP tool integration.
- Developing asynchronous Python applications.
- Creating Telegram-based AI interfaces.
- Browser automation and web research.
- Working with local JSON data.
- Managing environment variables and application security.

## Security

Credentials and authentication tokens should be stored locally and excluded from version control.

The project uses fictional employee records for demonstration purposes.

## Project Status

LocalAgent is an experimental personal AI project under active development. Further work will focus on improving reliability, security, configuration and expanding the available tools.

**Developer:** Jase  
**Project:** LocalAgent
