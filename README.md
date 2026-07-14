# CareerPilot AI

CareerPilot AI is an AI-powered application that recommends suitable job roles based on a user's profile or resume. The project uses Large Language Models (LLMs) to analyze user information and generate personalized career recommendations.

## Features

- Manual profile input
- Resume upload (.pdf and .docx)
- AI-based resume parsing
- Profile validation
- Job role recommendations

## Tech Stack

- Python
- LangChain
- Google Gemini 2.5 Flash
- pypdf
- python-docx

## Project Structure

```
CareerPilotAI/
│
├── agents/
├── prompts/
├── utils/
├── app.py
├── config.py
├── state.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
python app.py
```

## Status

🚧 The project is currently under development, with additional features and improvements being added.