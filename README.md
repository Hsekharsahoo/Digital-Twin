---
title: twin
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---

# Digital Twin

An interactive AI digital twin chat application built with Gradio and Gemini. It answers questions about Himanshu's background, skills, and experience using his LinkedIn profile and personal summary, and sends real-time Pushover notifications for contact requests or unanswered questions.

**Live App:** https://digital-twin-2vfs.onrender.com/

## Features

- **Conversational Persona** — Answers questions grounded in `linkedin.pdf` and `summary.txt` via `gemini-3.1-flash-lite`.
- **Tool Calling & Notifications** — Uses OpenAI-compatible function calling (`tools.py`) to record user contact details and log unanswered questions through Pushover.
- **Custom Chat UI** — Full-window Gradio 6 chat interface with custom dark-blue/yellow styling, starter prompts, and keyboard-first focus handling (`styles.py`).

## Tech Stack

- **UI:** Gradio (`6.14.0`)
- **LLM:** Gemini (`gemini-3.1-flash-lite`) via the OpenAI Python SDK
- **Document Parsing:** `pypdf`
- **Notifications:** Pushover (`requests`)
- **Hosting:** Render

## Project Structure

```text
.
├── app.py            # Gradio ChatInterface and Gemini tool-calling loop
├── context.py        # System prompt built from summary.txt and linkedin.pdf
├── tools.py          # Function-calling schemas and Pushover notification handlers
├── styles.py         # Custom CSS, JS, and starter example prompts
├── assets/           # User and assistant SVG avatars
├── linkedin.pdf      # Profile context
├── summary.txt       # Personal summary context
├── requirements.txt  # Python dependencies
└── render.yaml       # Render Blueprint configuration
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Hsekharsahoo/Digital-Twin.git
   cd Digital-Twin
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or with uv:
   uv sync
   ```

3. **Configure environment variables**

   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   PUSHOVER_USER=your_pushover_user_key
   PUSHOVER_TOKEN=your_pushover_app_token
   ```

4. **Run the app**
   ```bash
   python app.py
   # or with uv:
   uv run app.py
   ```
   Open `http://127.0.0.1:7860` in your browser.

## Deployment (Render)

This repository includes [render.yaml](render.yaml) for one-click Blueprint deployment on Render:

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python app.py`
- **Environment Variables:** `GEMINI_API_KEY`, `PUSHOVER_USER`, `PUSHOVER_TOKEN`
