from pathlib import Path

from openai import OpenAI
import os
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = "gemini-3.1-flash-lite"

gemini = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GEMINI_API_KEY")
)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat(message, history):
    messages = system + history + [{"role": "user", "content": message}]
    response = gemini.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = gemini.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


HERE = Path(__file__).parent

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        fill_height=True,
        title="Himanshu",
        description="online",
        textbox=gr.Textbox(
            placeholder="Message",
            show_label=False,
            container=False,
            lines=1,
            max_lines=4,
        ),
        chatbot=gr.Chatbot(
            show_label=False,
            height="100%",
            layout="bubble",
            buttons=[],
            feedback_options=[],
            avatar_images=(
                str(HERE / "assets" / "you.svg"),
                str(HERE / "assets" / "twin.svg"),
            ),
        ),
    ).launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", 7860)),
        css=CSS,
        js=JS,
        theme=gr.themes.Soft(primary_hue="blue"),
    )
