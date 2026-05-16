# Keynote Automation via MCP & Gemini

An AI agentic system that automates Apple Keynote using the Model Context Protocol (MCP) and Google's Gemini 2.5 Pro model. You can type natural language prompts, and the Gemini agent will intelligently orchestrate a series of UI automation tools to build your slide!

## 🏗 Project Architecture

- **`keynote_mcp_server.py`**: A FastMCP-based server that registers our UI automation actions as standard MCP tools.
- **`talk2mcp.py`**: The agent orchestrator. It uses `google-genai` to connect to the Gemini API, feeds it the system prompt, and maps the model's function calls to the MCP server's tools over `stdio`.
- **`tools/keynote_tools.py`**: The actual automation layer using `pyautogui` and `subprocess` to control Keynote via GUI inputs and basic AppleScript actions.
- **`prompts/system_prompt.txt`**: Strict agentic rules dictating the step-by-step workflow for the Gemini model to follow.

## 🛠️ Prerequisites

1. **Python 3.10+**
2. **Apple Keynote** (installed on macOS)
3. **Accessibility Permissions**: You will need to grant terminal/cursor applications accessibility permissions in macOS System Settings so that `pyautogui` can perform clicks and keystrokes.
4. **Google Gemini API Key**: Grab one from Google AI Studio.

## 🚀 How to Run

Follow these steps to set up and run the application:

### 1. Create & Activate a Virtual Environment
```bash
# Navigate to the project directory
cd /Users/mahipal/Desktop/My_Plugins/keynote_automation

# Create a virtual environment (if you don't have one)
python -m venv venv

# Activate the virtual environment
source venv/bin/activate
```

### 2. Install Dependencies
Install all the required Python packages (`mcp`, `fastmcp`, `pyautogui`, `google-genai`, `python-dotenv`):
```bash
pip install -r requirements.txt
```

### 3. Add Your API Key
The application uses a `.env` file to securely load your Gemini API Key.
1. Open the `.env` file in the root of the project directory.
2. Replace the placeholder with your actual key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

### 4. Run the Agent
The orchestrator (`talk2mcp.py`) automatically spins up the MCP server in the background and connects to it.
```bash
python talk2mcp.py
```

### 5. Give it a Prompt!
When the terminal shows `USER PROMPT:`, give the agent a command like:
> "Open keynote, create a new slide, draw a rectangle and add some text to it."

Sit back and watch as Gemini automatically opens Keynote, generates a new slide, focuses the canvas, drops a rectangle, and types your text.

## ⚠️ Troubleshooting

- **PyAutoGUI fails to click/type**: Go to **System Settings > Privacy & Security > Accessibility** and ensure your Terminal app (or cursor editor) is toggled ON.
- **"Keynote opened" but nothing happens**: Make sure Keynote isn't stalled on an update prompt or a welcome screen. The automation expects to be able to hit `cmd+n` immediately.
