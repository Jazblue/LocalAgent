from mcp.server.fastmcp import FastMCP
import json
import psutil
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import ipaddress
import socket
from playwright.async_api import async_playwright
import traceback



mcp = FastMCP("Jase Python Tools")

@mcp.tool()
def calculate(expression: str) -> str:
    """Perform a basic arithmetic calculation."""
    import ast
    import operator

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                evaluate(node.left),
                evaluate(node.right)
            )

        raise ValueError("Unsupported calculation")

    return str(evaluate(ast.parse(expression, mode="eval").body))
@mcp.tool()
def read_employees() -> str:
    """Read employee information from the local JSON file."""
    with open("employees.json", "r") as file:
        data = json.load(file)

    return json.dumps(data, indent=2)

@mcp.tool()
def get_employee(name: str) -> str:
    """Find an employee by their name."""
    with open("employees.json", "r") as file:
        data = json.load(file)

    for employee in data["employees"]:
        if employee["name"].lower() == name.lower():
            return json.dumps(employee, indent=2)

    return f"No employee found with the name {name}"

@mcp.tool()
def get_holiday_balance(name: str) -> str:
    """Calculate an employee's remaining annual leave."""

    with open("employees.json", "r") as file:
        data = json.load(file)

    for employee in data["employees"]:
        if employee["name"].lower() == name.lower():

            allowance = employee["annual_leave"]
            taken = employee["days_taken"]
            remaining = allowance - taken

            return (
                f"{employee['name']} has "
                f"{remaining} days of annual leave remaining."
            )

    return f"No employee found with the name {name}"


@mcp.tool()
def add_employee(
    name: str,
    department: str,
    annual_leave: int = 25,
    days_taken: int = 0
) -> str:
    """Add a new employee to the local JSON file."""

    if not name.strip():
        return "Employee name cannot be blank."

    if not department.strip():
        return "Department cannot be blank."

    if annual_leave <= 0:
        return "Annual leave must be greater than zero."

    if days_taken < 0 or days_taken > annual_leave:
        return "Days taken must be between 0 and the annual leave allowance."

    with open("employees.json", "r") as file:
        data = json.load(file)

    for employee in data["employees"]:
        if employee["name"].lower() == name.strip().lower():
            return f"{name} already exists."

    new_employee = {
        "name": name.strip(),
        "department": department.strip(),
        "annual_leave": annual_leave,
        "days_taken": days_taken
    }

    data["employees"].append(new_employee)

    with open("employees.json", "w") as file:
        json.dump(data, file, indent=4)

    return f"{name} has been successfully added."

@mcp.tool()
def get_pc_status() -> str:
    """Report CPU, memory and disk usage on this PC."""

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = psutil.disk_usage("C:\\")

    return (
        f"CPU usage: {cpu}%\n"
        f"RAM usage: {memory.percent}%\n"
        f"Available RAM: {memory.available / (1024 ** 3):.2f} GB\n"
        f"Disk usage: {disk.percent}%\n"
        f"Free disk space: {disk.free / (1024 ** 3):.2f} GB"
    )

@mcp.tool()
def list_project_files() -> str:
    """List files and folders inside the LocalAgent project."""

    import os

    project_folder = r"C:\Users\Administrator\Desktop\Projects\LocalAgent"

    results = []

    for item in os.listdir(project_folder):
        full_path = os.path.join(project_folder, item)

        if os.path.isfile(full_path):
            size = os.path.getsize(full_path) / 1024
            results.append(f"File: {item} ({size:.2f} KB)")
        else:
            results.append(f"Folder: {item}")

    return "\n".join(results)


@mcp.tool()
def web_search(query: str) -> str:
    """Search the internet and return relevant results."""

    results = DDGS().text(query, max_results=5)

    return json.dumps(results, indent=2)

@mcp.tool()
def read_webpage(url: str) -> str:
    """Read the text content of a webpage."""

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return "Only HTTP and HTTPS URLs are allowed."

    if not parsed.hostname:
        return "Invalid URL."

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()

        text = soup.get_text(separator=" ", strip=True)

        return text[:10000]

    except requests.RequestException as error:
        return f"Unable to read webpage: {error}"

def is_safe_public_url(url: str) -> bool:
    """Only allow URLs pointing to public internet addresses."""

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False

        if not parsed.hostname or parsed.username or parsed.password:
            return False

        hostname = parsed.hostname

        if hostname.lower() == "localhost":
            return False

        addresses = socket.getaddrinfo(
            hostname,
            parsed.port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM
        )

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                return False

        return True

    except (ValueError, socket.gaierror, OSError):
        return False


@mcp.tool()
async def open_browser(url: str) -> str:
    """Open a website in Chromium and return its title and text."""

    if not is_safe_public_url(url):
        return "Blocked: URL is not a safe public internet address."

    browser = None

    try:
        async with async_playwright() as p:

            browser = await p.chromium.launch(headless=True)

            page = await browser.new_page()

            async def check_request(route):
                if is_safe_public_url(route.request.url):
                    await route.continue_()
                else:
                    await route.abort()

            await page.route("**/*", check_request)

            await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            title = await page.title()

            content = await page.locator("body").inner_text()

            return (
                f"Page title: {title}\n\n"
                f"Page content:\n{content[:5000]}"
            )

    except Exception:
        return traceback.format_exc()

    finally:
        if browser:
            await browser.close()


@mcp.tool()
def reddit_tech_radar() -> str:
    """Find five interesting IT discussions across five technology categories."""

    categories = {
        "AI & AI Agents": "AI agents LLM MCP automation",
        "Cybersecurity": "cybersecurity vulnerabilities security tools",
        "Cloud Computing": "AWS Azure cloud serverless",
        "DevOps & Infrastructure": "DevOps Docker Kubernetes Linux",
        "Developer Technology": "Python programming open source developer tools"
    }

    report = []

    for category, query in categories.items():
        try:
            results = DDGS().text(
                query + " Reddit",
                max_results=5,
                backend="auto"
            )

            reddit_results = [
                result for result in results
                if "reddit.com" in result.get("href", "")
            ]

            report.append({
                "category": category,
                "discussion": reddit_results[0] if reddit_results else None
            })

        except Exception as e:
            report.append({
                "category": category,
                "error": str(e)
            })

    return json.dumps(report, indent=2)


if __name__ == "__main__":
    mcp.run()
