# LocalAgent – Personal Local AI Assistant

A locally hosted AI assistant built with Python, Qwen 3.5 4B, LM Studio, Telegram and the Model Context Protocol (MCP). Bionic was also used during development.

LocalAgent explores how a lightweight language model can interact with external tools, conduct research and automate tasks through a conversational interface.

I built LocalAgent to explore how a locally hosted AI model can do more than generate chat responses. Using Python, LM Studio and Qwen 3.5 4B, I developed an assistant workflow connected to a custom MCP server that I designed and built using FastMCP. The server exposes eleven Python tools that the assistant can call to retrieve information and carry out tasks.

Through this project, I gained practical experience defining tools, validating inputs, handling returned results, connecting an MCP client to a server, and integrating components including a local model API and a Telegram interface.

The tools cover calculations, fictional employee and holiday-balance data, PC information, project files, web research and browser interaction.

**The part I’m most proud of is building the MCP server myself** rather than relying entirely on a ready-made integration. It helped me understand how an AI application can connect to functions and data through a structured tool interface. I also worked through real integration and performance issues, documented the limitations I observed, and learned why validation, error handling and repeatable testing matter.

This is an experimental portfolio project, not a production service. The published source code and documentation are available for technical review; local model performance and some research/browser behaviours remain limitations to improve.

---

## Project Overview

LocalAgent connects a locally hosted AI model to a Telegram bot and a collection of custom Python tools.

The project demonstrates practical experience with local AI models, Python development, tool calling, MCP integration and browser automation.

## Why the Model Context Protocol Matters

The Model Context Protocol (MCP) provides a structured way for an AI application to communicate with external tools and data sources. Instead of building every capability directly into the language model, an application can connect to an MCP server, discover the tools it makes available, send the required inputs and receive results.

Building my own MCP server helped me understand this interaction in practice: how tools are exposed, how the client and server communicate, and how returned results become part of the assistant's response. It also showed me how an assistant can be extended with new capabilities without changing the underlying model.

## Main Components

1. **User** – sends a request through Telegram.
2. **Python Telegram bot** – receives the message and manages the assistant workflow.
3. **Bionic agent workflow** – used during development to help coordinate model responses and tool use.
4. **LM Studio** – runs the local Qwen 3.5 4B model and exposes a local API.
5. **MCP client/server connection** – connects the assistant workflow to the custom Python MCP server.
6. **FastMCP server (`server.py`)** – exposes eleven custom Python tools.
7. **Tool results** – are returned to the assistant workflow so it can formulate a response.

## Architecture

The diagram below shows the main request and tool-execution path explored in this project. Bionic was part of the development setup; the custom FastMCP server contains the tools built for the project.

```mermaid
flowchart TD
    U[User] --> TG[Telegram chat]
    TG --> BOT[Python Telegram bot / orchestration]
    BOT <--> MODEL[LM Studio local API / Qwen 3.5 4B]
    BOT <--> MCP[Custom FastMCP server / server.py]
    MCP --> TOOLS[11 custom Python tools]
    TOOLS --> DATA[Local JSON data, PC information, web research and browser actions]
    TOOLS --> RESULT[Tool result]
    RESULT --> BOT
    MODEL --> BOT
    BOT --> REPLY[Response to user in Telegram]
```

**Request flow:** a user sends a message, the Python assistant workflow works with the locally hosted model, and when a tool is needed it can call the custom MCP server. The tool result is passed back into the assistant workflow to help produce the reply.

## Biggest Learning Curve – Building a Custom MCP Server

The biggest learning curve in this project was designing and building my own Model Context Protocol (MCP) server using Python and FastMCP. Rather than relying only on pre-built integrations, I created a server that exposed my own tools for an AI assistant to discover and use.

This involved learning how to:

- Define Python functions as MCP tools and expose them through a FastMCP server.
- Understand how an MCP client communicates with an MCP server.
- Connect the tool server to an AI assistant workflow.
- Pass tool inputs, execute functions and return results to the assistant.
- Troubleshoot integration issues across Python, the local model API, the agent workflow and Telegram.

This was a particularly valuable step because it moved the project beyond a simple chatbot. It gave me hands-on experience with the architecture that allows an AI application to interact with external functions and data.

## Custom MCP Tool Catalogue

The `server.py` version documented for this project exposed eleven tools:

| MCP tool | What it does |
|---|---|
| `calculate` | Performs basic arithmetic calculations. |
| `read_employees` | Reads the local demonstration employee records. |
| `get_employee` | Looks up an employee by name. |
| `get_holiday_balance` | Calculates an employee's remaining annual leave. |
| `add_employee` | Adds an employee record to the local JSON data. |
| `get_pc_status` | Reports local CPU, memory and disk information. |
| `list_project_files` | Lists files and folders in the project directory. |
| `web_search` | Searches the web using DuckDuckGo. |
| `read_webpage` | Retrieves and extracts webpage text. |
| `open_browser` | Uses Playwright to open and interact with public webpages. |
| `reddit_tech_radar` | Searches Reddit for technology discussions across several topics. |

These are the tools present in the published server code. They are project experiments, not a claim that every integration has been independently security-audited or production-hardened.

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
├── server.py          # Custom FastMCP server and Python tools
├── telegram_bot.py    # Telegram interface and assistant workflow
├── employees.json     # Fictional demonstration employee data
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

## Troubleshooting and Lessons Learned

A significant part of the development involved getting the separate components to work reliably together. Some of the practical challenges and lessons included:

- **Model performance:** A locally hosted model can be much slower than a hosted service, particularly when loading the model or handling multi-step tool requests.
- **Tool inputs and results:** Tool definitions, input validation and clear return values matter. The assistant needs results in a predictable format to continue its workflow.
- **Integration and timeouts:** Troubleshooting meant checking the Python orchestration, local model API, MCP client/server connection and Telegram interface rather than assuming one component was responsible.
- **Smaller-model limitations:** A lightweight model can be useful for local experimentation, but tool selection and multi-step reasoning are not always consistent. Testing and clear tool descriptions are important.

These issues helped me learn to isolate problems across components, inspect inputs and outputs, and treat performance and reliability as part of the overall design.

## How This Connects to AWS and AgentCore

LocalAgent gave me practical experience with concepts that are also relevant to managed agent services in AWS: connecting an AI workflow to tools, defining clear tool interfaces, passing validated inputs, and handling tool results.

This provides a useful foundation for exploring **Amazon Bedrock AgentCore**, particularly its Gateway capabilities for connecting agents to tools and services through structured interfaces. LocalAgent is a separate, locally hosted learning project; it does not currently run on AWS or use AgentCore. The connection is the experience and concepts I can build on as I continue developing my AWS skills.

## Learning Outcomes

This project has provided practical, hands-on experience in:

- Designing and building a custom MCP server with Python and FastMCP.
- Defining, exposing and connecting eleven custom tools to an AI assistant.
- Understanding MCP client/server communication and tool execution.
- Integrating a locally hosted language model through the LM Studio API.
- Developing a Telegram-based conversational interface and Python orchestration.
- Using Playwright for browser automation and Python libraries for web research.
- Working with JSON data, asynchronous Python and environment-based configuration.
- Troubleshooting model latency, tool execution and integration timeouts.

**Key takeaway:** the most significant learning achievement was understanding how to build the MCP layer that connects an AI assistant to tools I had written myself.

## Security and Project Limitations

Credentials and authentication tokens should be stored locally and excluded from version control. The project uses fictional employee records for demonstration purposes.

This is a learning project, not a production-ready service. The web-reading and browser tools have different URL validation behaviour and should not be treated as a hardened security boundary. Review and strengthen input validation, network protections and error handling before adapting the code for real users or sensitive data.

## Project Status

LocalAgent is an experimental personal AI project published as a learning and portfolio project. The development environment and model runner may change; Bionic was used during development but has since been removed from the author's PC. The source code and documentation remain available for review. Further improvements could include clearer setup instructions, stronger URL validation, improved timeout handling and repeatable end-to-end testing.

**Developer:** Jase  
**Project:** LocalAgent

---

## Setup and Installation Guide

This guide explains how to prepare a Windows PC to run the published LocalAgent project. The instructions use PowerShell and assume you have downloaded or cloned this repository.

### 1. Install the prerequisites

You will need:

- **Python 3.11 or later** – used to run the Telegram bot, MCP client and custom MCP server. A recent Python version is recommended.
- **LM Studio** – runs the language model locally and provides the OpenAI-compatible API used by LocalAgent.
- **A compatible Qwen 3.5 4B model file** – download the Qwen 3.5 4B model from the LM Studio model catalogue or another trusted model source supported by LM Studio. Choose a quantisation that your computer can comfortably run.
- **Telegram** – install the Telegram app on your phone or computer so you can talk to your bot.
- **Git (optional)** – useful for cloning the repository and keeping your local copy up to date.

Bionic was used during development, but it is not required to run the published Python application.

### 2. Download and configure LM Studio

1. Download and install LM Studio from [lmstudio.ai](https://lmstudio.ai/).
2. Open LM Studio and go to its model search/discovery area.
3. Search for a **Qwen 3.5 4B** model and download a suitable quantised version. The best quantisation depends on your available RAM and GPU memory; a smaller quantisation may be easier to run on modest hardware.
4. Open the model in LM Studio and load it. The first load can take some time.
5. Open the **Local Server** area in LM Studio.
6. Start the local server using port **1234**. LocalAgent is configured to send chat-completion requests to:

   `http://localhost:1234/v1/chat/completions`

7. Keep LM Studio open and the model loaded while using LocalAgent.

**Check the model identifier:** the Telegram application currently sends the model name `qwen3.5-4b` in its API request. If LM Studio shows a different model identifier for the model you loaded, update the `MODEL` value near the top of `telegram_bot.py` so it matches the identifier exposed by your LM Studio server. The server URL is defined by `LM_STUDIO_URL` in the same file; change it only if you deliberately use a different host or port.

### 3. Download the LocalAgent project

Clone the repository:

```powershell
git clone https://github.com/Jazblue/LocalAgent.git
cd LocalAgent
```

If you have already downloaded the repository as a ZIP file, extract it and open PowerShell in the extracted `LocalAgent` folder instead.

The main files are:

- `telegram_bot.py` – Telegram interface and assistant workflow.
- `server.py` – custom FastMCP server and the eleven Python tools.
- `employees.json` – fictional demonstration employee data.

### 4. Create a Python environment and install dependencies

From the project folder, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, you can either use Command Prompt and run `.venv\Scripts\activate.bat`, or follow Microsoft's guidance for your PowerShell execution policy. Do not change system-wide security settings just to activate this environment.

Install the packages used by the published source files:

```powershell
pip install fastmcp psutil ddgs requests beautifulsoup4 playwright python-telegram-bot
```

Install the Chromium browser required by the Playwright browser tool:

```powershell
playwright install chromium
```

The dependencies provide:

- **FastMCP** – defines and runs the custom MCP server; it also provides the MCP client/server SDK used by the project.
- **psutil** – reads local CPU, memory and disk information.
- **ddgs** – performs web searches.
- **requests** and **beautifulsoup4** – retrieve and extract webpage text.
- **Playwright** – automates a Chromium browser.
- **python-telegram-bot** – connects the assistant to Telegram.

The project currently does not include a pinned dependency lock file, so these commands install current compatible package releases. For a reproducible environment, record the working versions after installation with `pip freeze > requirements.txt`.

### 5. Create and configure your Telegram bot

1. Open Telegram and search for the verified **@BotFather** account.
2. Send `/newbot` and follow its instructions to choose a display name and a unique username.
3. BotFather will provide a bot token. Treat this token like a password: anyone who obtains it may be able to control your bot.
4. In the same PowerShell window where you will run LocalAgent, set the token as an environment variable:

   ```powershell
   $env:TELEGRAM_BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"
   ```

   Replace the example text with your own token. This sets it for the current PowerShell session only. If you open a new terminal, set it again.

5. Do not paste your token into source code, commit it to Git, or publish it in screenshots. If a token is exposed, revoke it through BotFather and generate a replacement.

### 6. Start LocalAgent

Check that:

- LM Studio is open.
- The Qwen 3.5 4B model is loaded.
- The LM Studio local server is running on port 1234.
- Your virtual environment is active.
- `TELEGRAM_BOT_TOKEN` is set in the current PowerShell window.

From the repository folder, start the Telegram bot:

```powershell
python telegram_bot.py
```

The bot process starts the MCP server as a local child process using Python's standard input/output transport, so you do not need to launch `server.py` separately. Keep the terminal open while the bot is running. Open your Telegram bot, press **Start**, and send a simple message to test the connection before trying a request that needs tools.

### 7. Basic troubleshooting

- **The bot says the token is missing:** set `$env:TELEGRAM_BOT_TOKEN` again in the same PowerShell window and restart the script.
- **The model API cannot be reached:** check that LM Studio's local server is running, the model is loaded, and the URL and port in `telegram_bot.py` match the server settings.
- **The model returns a model-not-found error:** compare the model identifier in LM Studio with the `MODEL` value in `telegram_bot.py`.
- **Browser automation fails:** run `playwright install chromium` again from the activated virtual environment.
- **A package import fails:** check that the virtual environment is active, then rerun the dependency installation command.
- **Responses are slow:** local inference speed depends on your CPU, GPU, RAM, model quantisation and other applications running on the computer. Tool calls can take longer than a normal chat response.

These steps describe a local development setup, not a hosted service. Keep the application and model running on the computer that hosts them. Review the security and project-limitations section before exposing the bot or its tools to other people.

