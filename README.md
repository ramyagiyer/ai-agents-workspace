# Python AI Agents Workspace

Welcome to your AI agents workspace built with the Google Antigravity SDK! This project demonstrates how to build and orchestrate autonomous AI agents using Python and the Gemini models.

## Setup Instructions

### 1. Configure the active workspace
In the Antigravity IDE, make sure to open this folder (`/Users/ramya/.gemini/antigravity-ide/scratch/ai-agents-workspace`) as your active workspace.

### 2. Set up virtual environment and install dependencies
Initialize a virtual environment to manage dependencies cleanly:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Add your Gemini API Key
1. Copy the template environment file:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file and insert your API key from [Google AI Studio](https://aistudio.google.com/app/api-keys):
   ```text
   GEMINI_API_KEY=AIzaSy...
   ```

## Running the Examples

### Simple Agent
A minimal agent displaying how to handle asynchronous streaming chat.
```bash
python simple_agent.py
```

### Agent with Tools
Demonstrates how to equip an agent with custom Python functions as tools, using `ToolContext` to maintain state across turns.
```bash
python agent_with_tool.py
```
