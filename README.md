cat > README.md << 'EOF'
# ollama-study-bot

Assistant de révision 100% local basé sur Ollama + RAG + LangChain + Gradio.

## Fonctionnalités
- Upload de cours PDF
- Chat intelligent sur tes documents
- Génération de QCM automatique
- Création de fiches de révision

## Stack
- LLM : Mistral via Ollama (local)
- Embeddings : nomic-embed-text
- Vector store : FAISS
- Interface : Gradio

## Installation
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Lancement
```bash
python app.py
```
EOF