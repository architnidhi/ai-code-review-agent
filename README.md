# 🤖 AI Code Review Agent

An autonomous AI agent that reviews code, generates documentation, and suggests improvements.

## Features
- Automated code review on pull requests
- AI-powered code analysis
- Documentation generation
- Performance optimization suggestions
- Security vulnerability detection

## Tech Stack
- Python 3.10+
- OpenAI GPT-4
- GitHub Actions
- FastAPI

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your API keys
4. Run the dashboard: `uvicorn src.main:app --reload`

## GitHub Actions Setup

Add these secrets to your repository:
- `OPENAI_API_KEY`: Your OpenAI API key
- `GITHUB_TOKEN`: Automatically provided by GitHub Actions

## Usage

The agent automatically reviews all new pull requests and provides feedback through comments.

## License
MIT
