# Local AI Agent with RAG

A local Retrieval-Augmented Generation (RAG) agent that answers natural-language questions about restaurant reviews. It runs entirely on your machine using Ollama — no cloud APIs required.

## How It Works

1. Restaurant reviews from `restaurant_reviews.csv` are embedded and stored in a local ChromaDB vector store
2. When you ask a question, the top 5 semantically similar reviews are retrieved
3. Those reviews are passed to a local LLM (Llama 3.2) which generates a grounded answer

## Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com) installed and running

Pull the required models:

```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

## Setup

```bash
# Clone the repo and enter the directory
cd local-ai-agent-with-rag

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## LangSmith Tracing (optional)

[LangSmith](https://smith.langchain.com) provides tracing and observability for every chain run.

1. Copy the example env file and fill in your API key:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env`:
   ```
    LANGSMITH_TRACING=true
    LANGSMITH_ENDPOINT=langsmith_endpoint
    LANGSMITH_API_KEY=langsmith_api_key
    LANGSMITH_PROJECT=langsmith_project
   ```
3. Get your API key from [smith.langchain.com](https://smith.langchain.com) → Settings → API Keys.

When tracing is enabled, each question/answer run will appear in your LangSmith project dashboard. To disable, set `LANGCHAIN_TRACING_V2=false` or remove the `.env` file.

## Usage

```bash
python main.py
```

The agent starts an interactive loop. Type your question and press Enter to get an answer. Enter `q` to quit.

```
----------------------
Enter your question (q to quit): Is the pizza any good?

Most people praise the pizza for its crispy crust and fresh toppings,
though a few found the sauce too sweet for their taste.
```

## Project Structure

```
├── main.py                  # Interactive REPL — retrieves reviews and queries the LLM
├── vector.py                # Embeds the CSV and sets up the ChromaDB retriever
├── restaurant_reviews.csv   # Source data (122 reviews)
├── restaurant_reviews_db/   # Persisted ChromaDB vector store (auto-created on first run)
├── .env.example             # LangSmith env var template
└── requirements.txt
```

The vector store is created automatically on the first run. To rebuild it from scratch (e.g. after editing the CSV):

```bash
rm -rf restaurant_reviews_db/
python main.py
```

## Tech Stack

| Component | Library |
|-----------|---------|
| LLM | Ollama (`llama3.2`) via `langchain-ollama` |
| Embeddings | Ollama (`mxbai-embed-large`) |
| Vector store | ChromaDB via `langchain-chroma` |
| Orchestration | LangChain |
| Data loading | pandas |
