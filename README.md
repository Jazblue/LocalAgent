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

## Performance and Hardware Considerations

LocalAgent runs the language model locally, so response speed depends heavily on the computer running it. Your experience may be very different depending on the CPU, GPU, available RAM, memory bandwidth and other applications running at the same time.

During development on the author's PC, loading the Qwen 3.5 4B model took approximately **20 minutes**. Once loaded, some prompts took around **3–7 minutes** to complete. These are real timings from the development machine, not guaranteed timings for every computer. A more powerful system may be considerably faster, while a lower-powered system may take longer.

**Before trying LocalAgent, please be aware:**

- The first model load can take a while. Allow time for it to finish before assuming the application has stopped responding.
- Tool-using requests can take longer than ordinary chat because the model may need to reason, call one or more tools and process their results.
- Keep an eye on CPU, GPU and memory usage while the model is loading and responding. Closing other demanding applications may help if your PC is short on resources.
- Start with a simple, short prompt while checking how your own hardware performs.
- Be patient: local inference avoids relying on a hosted model service, but it does not guarantee fast responses.

The project is an experiment in making local AI and tool calling work on everyday hardware. The slower response times encountered during development are part of the practical limitations being explored.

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
