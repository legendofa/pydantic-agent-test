# Pydantic AI Fashion Agent

This project implements a Pydantic AI-powered fashion recommendation agent. The agent composes a full outfit based on user constraints and a vector database of fashion items. It also generates an image of the final outfit.

## Project Structure

```
.
├── agent
│   ├── __init__.py
│   ├── fashion_agent.py
│   ├── image_generator.py
│   └── tools.py
├── database.py
├── fashion_db
│   ├── fashion_clip.index
│   └── fashion_clip.jsonl
├── main.py
├── .env
├── .env.example
└── README.md
```

## Setup

1. **Clone the repository:**

   ```bash
   git clone <repository-url>
   cd pydantic-agent-test
   ```

2. **Create a virtual environment and install dependencies:**

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**

   Create a `.env` file by copying the `.env.example` file:

   ```bash
   cp .env.example .env
   ```

   Add your OpenAI API key to the `.env` file:

   ```
   OPENAI_API_KEY=your-openai-api-key
   ```

## Usage

To run the fashion agent, execute the `main.py` script:

```bash
python main.py
```

The agent will prompt you for input. You can provide constraints like:

- "I'm looking for a summer dress from Zara under $50."
- "Show me some Nike sneakers."

To exit the application, type `exit`.
