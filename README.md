# CalmyResults Discord Bot

CalmyResults is a simple, beginner-friendly Discord bot that combines two class projects into one clean, robust application:
1. **A Calculator Bot** that performs basic mathematical operations (+, -, *, /) and handles errors like division by zero.
2. **An AI Assistant** powered by the official Google Gemini API (`google-genai` SDK) that answers user questions.

This project is structured specifically to be simple to run, secure, and easy for students to explain during a classroom test.

---

## Features

- **Four-Function Calculator**: Supports addition (`!add`), subtraction (`!sub`), multiplication (`!mul`), and division (`!div`).
- **Smart Formatting**: Results display clean formatting (e.g. `10 + 5 = 15` instead of `10.0 + 5.0 = 15.0`).
- **AI Integration**: Query Google's Gemini models using the `!ai` command.
- **Robust Error Handling**: Handles division by zero, invalid input (non-numbers), missing command parameters, missing environment configuration, and Gemini API/network errors gracefully without crashing the bot.
- **Help Command**: The `!helpme` command lists all available commands with clear examples.
- **Secure Credentials**: All sensitive API keys and tokens are loaded from a `.env` file and excluded from version control via `.gitignore`.

---

## Requirements

- **Python Version**: Python 3.10 or higher is required.

---

## Setup Instructions

### 1. Create a Discord Bot and Get a Token

To connect this code to Discord, you need to create a Discord bot application:
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Click **New Application** and give it a name (e.g., *CalmyResults*).
3. Navigate to the **Bot** tab on the left sidebar and click **Add Bot**.
4. Under **Token**, click **Reset Token** and copy the generated token. Keep this token safe; this is your `DISCORD_TOKEN`.
5. Scroll down to the **Privileged Gateway Intents** section and turn **ON** the **Message Content Intent**. This is required for the bot to read prefix commands (like `!`).
6. Navigate to the **Installation** (or **OAuth2 -> URL Generator**) tab.
   - Choose the `bot` scope.
   - Under bot permissions, select:
     - *Send Messages*
     - *Read Message History*
   - Copy the generated URL and paste it into your browser to invite the bot to your Discord server.

### 2. Obtain a Google Gemini API Key

To use the AI capabilities, you need an API key from Google:
1. Go to [Google AI Studio](https://aistudio.google.com/).
2. Log in with your Google account.
3. Click **Get API key** and select **Create API key**.
4. Copy the generated key. This is your `GEMINI_API_KEY`.

### 3. Create the Configuration File (`.env`)

In the root directory of your project, copy the template `.env.example` file and rename it to `.env`:

```env
DISCORD_TOKEN=your_discord_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```

> [!WARNING]
> Never share or commit your `.env` file. It contains your private keys. The project `.gitignore` is already set up to prevent this file from being pushed to Git.

### 4. Install Dependencies

It is highly recommended to use a virtual environment:

1. **Open your terminal** in the project folder (`c:\Users\CG\Desktop\Calc`).
2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```
3. **Activate the virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt)**:
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Bot

To start the bot, run the following command with your virtual environment active:

```bash
python bot.py
```

Upon a successful connection, you should see the following message printed in your terminal:
```text
CalmyResults is online as CalmyResults#1234
```

---

## Available Commands and Examples

| Command | Action | Example Input | Expected Response |
|---------|--------|---------------|-------------------|
| `!helpme` | Lists all available commands | `!helpme` | CalmyResults Commands... (lists commands) |
| `!add` | Adds two numbers | `!add 10 5` | `Addition: 10 + 5 = 15` |
| `!sub` | Subtracts the second number from the first | `!sub 10 5` | `Subtraction: 10 - 5 = 5` |
| `!mul` | Multiplies two numbers | `!mul 10 5` | `Multiplication: 10 × 5 = 50` |
| `!div` | Divides the first number by the second | `!div 10 5` | `Division: 10 ÷ 5 = 2` |
| `!ai` | Prompts the Gemini AI | `!ai Explain Python in simple words.` | `CalmyResults AI:` (answers query) |

---

## Example Outputs and Classroom Demonstration Flow

During the classroom test, you can demonstrate the project functions in this exact sequence:

1. **Start the Bot**: Show the terminal online message.
2. **Addition**:
   - Input: `!add 20 10`
   - Output: `Addition: 20 + 10 = 30`
3. **Subtraction**:
   - Input: `!sub 20 10`
   - Output: `Subtraction: 20 - 10 = 10`
4. **Multiplication**:
   - Input: `!mul 20 10`
   - Output: `Multiplication: 20 × 10 = 200`
5. **Division**:
   - Input: `!div 20 10`
   - Output: `Division: 20 ÷ 10 = 2`
6. **Division by Zero (Error Handling)**:
   - Input: `!div 20 0`
   - Output: `Cannot divide by zero.`
7. **Gemini AI**:
   - Input: `!ai What is Artificial Intelligence?`
   - Output:
     ```text
     CalmyResults AI:
     Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems...
     ```
8. **Help Command**:
   - Input: `!helpme`
   - Output: Showcases the bot command registry and example usage.

---

## Troubleshooting

- **Error: `DISCORD_TOKEN is missing`**: Ensure your `.env` file exists in the exact root folder of the project and that the variable name is correctly written as `DISCORD_TOKEN`.
- **Bot doesn't respond to commands**:
  - Check if the bot is shown as online in your Discord server.
  - Verify that the **Message Content Intent** is enabled in the Discord Developer Portal under the Bot tab.
  - Check the terminal logs for any warnings or errors.
- **AI commands return `Gemini API key is not configured`**: Ensure your `GEMINI_API_KEY` is set in the `.env` file.
- **API Errors or connection problems**: Make sure you have a working internet connection, that your Gemini API key is valid, and check if you have exceeded any free tier rate limits.
