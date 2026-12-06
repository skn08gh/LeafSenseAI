---
title: LeafSense AI
sdk: gradio
sdk_version: 4.44.1
python_version: 3.10
app_file: app.py
---

# LeafSense AI

LeafSense AI is a Gradio app for plant identification, plant recommendations,
PlantPal chat, analysis history, and plant-care reminders.

## Features

- Plant-image analysis
- Environmental plant recommendations
- PlantPal chatbot
- Analysis history
- Plant-care watering and fertilizing reminders

## Run locally

### Requirements

- Python 3.11 or newer
- The Python packages listed in `requirements.txt`

### Installation

From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:7860`.

## Optional configuration

Copy `.env.example` to `.env` and add your Lyzr credentials:

```text
LYZR_API_KEY=your_api_key
LYZR_AGENT_ID=your_agent_id
LYZR_API_URL=https://agent-prod.studio.lyzr.ai/v3/inference/chat/
```

PlantPal will show a configuration error until valid credentials are supplied.
Never commit `.env` or publish API credentials.

## Plant-identification model

Plant identification requires both files in the project root:

- `plant_model.h5`
- `class_names.json`

The class names must correspond to the output classes of the model, in the
same order. These files are intentionally excluded from Git by `.gitignore`.
Without them, recommendations, reminders, history, and PlantPal can still
run, but image identification is unavailable.

## Deploy to Hugging Face Spaces

Hugging Face Spaces is the simplest option for this Gradio application:

1. Create a **new Space** with the **Gradio** SDK.
2. Upload this repository, or push it to the Space with Git.
3. Set `LYZR_API_KEY` and `LYZR_AGENT_ID` in the Space's **Settings > Variables and secrets**.
4. Upload `plant_model.h5` and `class_names.json` only if they are not already stored privately elsewhere.
5. Open the Space after it finishes building.

The app listens on `0.0.0.0` and port `7860` by default. Hosting platforms can
override the listening port through the `PORT` environment variable.

## Upload to GitHub

Do not upload `.env`, local virtual environments, training datasets, or the
model files unless you intentionally want to distribute them. The included
`.gitignore` excludes these sensitive or large items.

```powershell
git init
git add .
git commit -m "Initial LeafSense AI app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with the GitHub repository details.
GitHub stores source code but does not directly run this Python web app.
Deploy the repository to Hugging Face Spaces or another Python hosting platform.

## Plant-care reminders

Open the **Plant Care Reminders** tab, add a plant, and enter its last watering
and fertilizing dates. The app calculates estimated due dates from
`PlantCare_AI_Simple_Schedule.csv`. Reminder data is stored in the browser
that you use; it does not send operating-system notifications or sync between
devices.
