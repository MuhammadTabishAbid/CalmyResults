
import os
import sys
import asyncio

import discord
from discord.ext import commands
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# ==========================================
# CHECK DISCORD TOKEN
# ==========================================

if not DISCORD_TOKEN:
    print("ERROR: DISCORD_TOKEN is missing from .env")
    sys.exit(1)


# ==========================================
# INITIALIZE GEMINI
# ==========================================

gemini_client = None

if GEMINI_API_KEY:
    try:
        gemini_client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        print("Gemini API client initialized successfully.")

    except Exception as e:
        print(f"WARNING: Gemini initialization failed: {e}")

else:
    print("WARNING: GEMINI_API_KEY is missing.")


# ==========================================
# GEMINI MODEL FALLBACK LIST
# ==========================================

# The bot tries these models in order.
# If one is unavailable or fails, it tries the next one.

GEMINI_MODELS = [
    "gemini-3.7-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-2.5-flash",
]


# ==========================================
# DISCORD INTENTS
# ==========================================

intents = discord.Intents.default()
intents.message_content = True


# ==========================================
# CREATE DISCORD BOT
# ==========================================

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)


# ==========================================
# NUMBER FORMATTER
# ==========================================

def format_number(value):
    """Remove .0 from whole numbers."""

    if value.is_integer():
        return str(int(value))

    return str(value)


# ==========================================
# BOT READY
# ==========================================

@bot.event
async def on_ready():

    print(
        f"CalmyResults is online as {bot.user}"
    )


# ==========================================
# HELP COMMAND
# ==========================================

@bot.command()
async def helpme(ctx):
    """Show all available commands."""

    help_text = (
        "**🤖 CalmyResults Commands**\n\n"

        "**🧮 Calculator**\n"
        "`!add 10 5` → Addition\n"
        "`!sub 10 5` → Subtraction\n"
        "`!mul 10 5` → Multiplication\n"
        "`!div 10 5` → Division\n\n"

        "**🤖 AI Assistant**\n"
        "`!ai What is Python?`\n"
        "`!ai What is Artificial Intelligence?`\n"
        "`!ai Explain computers in simple words.`"
    )

    await ctx.send(help_text)


# ==========================================
# ADDITION
# ==========================================

@bot.command()
async def add(ctx, num1=None, num2=None):
    """Add two numbers."""

    if num1 is None or num2 is None:

        await ctx.send(
            "❌ Missing numbers.\n"
            "Use: `!add <number1> <number2>`"
        )

        return

    try:

        n1 = float(num1)
        n2 = float(num2)

    except ValueError:

        await ctx.send(
            "❌ Please enter valid numbers."
        )

        return

    result = n1 + n2

    await ctx.send(
        f"➕ **Addition:** "
        f"{format_number(n1)} + "
        f"{format_number(n2)} = "
        f"**{format_number(result)}**"
    )


# ==========================================
# SUBTRACTION
# ==========================================

@bot.command()
async def sub(ctx, num1=None, num2=None):
    """Subtract two numbers."""

    if num1 is None or num2 is None:

        await ctx.send(
            "❌ Missing numbers.\n"
            "Use: `!sub <number1> <number2>`"
        )

        return

    try:

        n1 = float(num1)
        n2 = float(num2)

    except ValueError:

        await ctx.send(
            "❌ Please enter valid numbers."
        )

        return

    result = n1 - n2

    await ctx.send(
        f"➖ **Subtraction:** "
        f"{format_number(n1)} - "
        f"{format_number(n2)} = "
        f"**{format_number(result)}**"
    )


# ==========================================
# MULTIPLICATION
# ==========================================

@bot.command()
async def mul(ctx, num1=None, num2=None):
    """Multiply two numbers."""

    if num1 is None or num2 is None:

        await ctx.send(
            "❌ Missing numbers.\n"
            "Use: `!mul <number1> <number2>`"
        )

        return

    try:

        n1 = float(num1)
        n2 = float(num2)

    except ValueError:

        await ctx.send(
            "❌ Please enter valid numbers."
        )

        return

    result = n1 * n2

    await ctx.send(
        f"✖️ **Multiplication:** "
        f"{format_number(n1)} × "
        f"{format_number(n2)} = "
        f"**{format_number(result)}**"
    )


# ==========================================
# DIVISION
# ==========================================

@bot.command()
async def div(ctx, num1=None, num2=None):
    """Divide two numbers."""

    if num1 is None or num2 is None:

        await ctx.send(
            "❌ Missing numbers.\n"
            "Use: `!div <number1> <number2>`"
        )

        return

    try:

        n1 = float(num1)
        n2 = float(num2)

    except ValueError:

        await ctx.send(
            "❌ Please enter valid numbers."
        )

        return

    if n2 == 0:

        await ctx.send(
            "❌ Cannot divide by zero."
        )

        return

    result = n1 / n2

    await ctx.send(
        f"➗ **Division:** "
        f"{format_number(n1)} ÷ "
        f"{format_number(n2)} = "
        f"**{format_number(result)}**"
    )


# ==========================================
# GEMINI AI FUNCTION
# ==========================================

async def ask_gemini(question):
    """
    Ask Gemini using automatic model fallback.

    The bot tries each model in GEMINI_MODELS.
    If one fails, it automatically tries the next model.
    """

    if not gemini_client:
        raise RuntimeError("Gemini client is not configured.")

    last_error = None

    for model in GEMINI_MODELS:
        try:
            print(f"Trying Gemini model: {model}")

            response = await gemini_client.aio.models.generate_content(
                model=model,
                contents=question,
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "You are CalmyResults AI, a helpful, friendly, "
                        "and beginner-friendly AI assistant. "
                        "Answer general questions clearly and accurately. "
                        "You can help with mathematics, programming, "
                        "technology, education, science, general knowledge, "
                        "and everyday questions. "
                        "Keep explanations easy to understand. "
                        "Do not unnecessarily refuse normal questions."
                    ),
                    max_output_tokens=500,
                ),
            )

            answer = getattr(response, "text", None)

            if answer:
                print(f"Gemini model succeeded: {model}")
                return answer, model

            print(f"Model {model} returned an empty response.")

        except Exception as e:
            last_error = e
            print(f"Model {model} failed: {type(e).__name__}: {e}")
            continue

    raise RuntimeError(f"All Gemini models failed. Last error: {last_error}")


# ==========================================
# AI COMMAND
# ==========================================

@bot.command()
async def ai(ctx, *, question=None):
    """Ask Gemini an AI question."""

    if not question:

        await ctx.send(
            "❌ Please provide a question.\n\n"
            "Example:\n"
            "`!ai What is Artificial Intelligence?`"
        )

        return

    if not gemini_client:

        await ctx.send(
            "❌ Gemini API is not configured.\n"
            "Please check your GEMINI_API_KEY."
        )

        return

    async with ctx.typing():

        try:

            answer, model_used = await ask_gemini(
                question
            )

            header = (
                "**🤖 CalmyResults AI:**\n"
            )

            # Discord message limit is 2000 characters.
            if len(header + answer) > 2000:

                answer = (
                    answer[:1900]
                    + "\n... (answer shortened)"
                )

            await ctx.send(
                header + answer
            )

            print(
                f"AI response sent using {model_used}"
            )

        except Exception as e:

            print(
                f"Gemini API Error: "
                f"{type(e).__name__}: {e}"
            )

            await ctx.send(
                "❌ Gemini could not answer right now.\n"
                "Please check the CMD window for details."
            )


# ==========================================
# COMMAND ERROR HANDLER
# ==========================================

@bot.event
async def on_command_error(ctx, error):

    if isinstance(
        error,
        commands.CommandNotFound
    ):

        return

    if isinstance(
        error,
        commands.MissingRequiredArgument
    ):

        await ctx.send(
            "❌ Missing required information.\n"
            "Use `!helpme` to see the correct commands."
        )

        return

    print(
        f"Command error: {type(error).__name__}: {error}"
    )

    await ctx.send(
        "❌ An unexpected error occurred."
    )


# ==========================================
# START BOT
# ==========================================

if __name__ == "__main__":

    try:

        bot.run(DISCORD_TOKEN)

    except discord.errors.LoginFailure:

        print(
            "ERROR: Discord login failed.\n"
            "Please check your DISCORD_TOKEN."
        )

        sys.exit(1)

    except Exception as e:

        print(
            f"ERROR: Unexpected startup error: {e}"
        )

        sys.exit(1)
