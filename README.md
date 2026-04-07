<<<<<<< HEAD
# CUSTOM_GPT
=======
# Custom GPT Math Assistant

A simple Python math assistant that uses Groq chat completions to answer math questions and explain concepts clearly.

## Setup

1. Create a Python virtual environment and activate it:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Set your Groq API key:

```powershell
$env:GROQ_API_KEY = "your_api_key_here"
```

4. Run the assistant:

```powershell
python math_assistant.py
```

## Web UI

Start the Flask web app:

```powershell
python -m app
```

Then open `http://127.0.0.1:5000` in your browser.

## Project structure

- `app/` — Flask application package for the math assistant web UI
- `config/` — app configuration settings
- `logger/` — logging package and runtime log setup
- `logs/` — runtime logs for the web app and CLI script
- `notebook/` — notebook assets or saved notebooks
- `static/` — web assets like CSS
- `templates/` — HTML templates for the Flask app
- `venv/` — virtual environment (ignored in git)

## Features

- Simple chat mode for one-off math questions
- Memory mode that retains conversation history across turns
- Uses `mistral-saba-24b` as the model

## Notes

- Do not hardcode secret keys in source files.
- Replace `your_api_key_here` with your actual Groq API key.
>>>>>>> 8e49930 (Initial commit)
# CUSTOM_GPT
