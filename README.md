# LegalAIBot

LegalAIBot is an intelligent assistant designed to help users with legal queries by leveraging advanced AI models and vector database technology. The project combines RAG (Retrieval Augmented Generation) pipeline, Pinecone vector database, Docling for document processing, and LangChain to provide accurate and contextual legal information.

## Directory Structure

```
LegalAIBot/
├── ChatOpenRouter/          # OpenRouter chat integration
│   └── chat_open_router.py
├── DataIngestor/            # Data ingestion utilities
│   └── DataIngestor.py
├── LegalAIBot/              # Core bot logic
│   └── LegalAIBot.py
├── files/                   # Document storage
├── media/                   # Project media assets
├── app.py                   # Streamlit web interface
├── constants.py             # Project constants
├── create_index.py          # Pinecone index creation
├── ingest_data.py           # Data ingestion script
├── simple_ingest.py         # Simplified ingestion script
├── main.py                  # Example usage script
├── requirements.txt         # Dependencies
└── .env.example             # Environment variables template
```

## Environment Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/siddhesh-desai/LegalAIBot.git
   cd LegalAIBot
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```
   
   Required environment variables:
   - `OPENROUTER_API_KEY` - OpenRouter API key
   - `PINECONE_API_KEY` - Pinecone vector database API key
   - `LANGSMITH_API_KEY` - LangSmith tracing API key
   - `HF_TOKEN` - Hugging Face token
   - `GOOGLE_API_KEY` - Google API key

5. **Initialize the vector database:**
   ```bash
   python create_index.py
   python ingest_data.py
   ```

6. **Run the application:**
   ```bash
   streamlit run app.py
   ```

The LegalAIBot interface will be available at `http://localhost:8501`