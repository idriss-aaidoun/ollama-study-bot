import gradio as gr
from src.ingest import ingest
from src.vector_store import create_vectorstore, load_vectorstore, vectorstore_exists
from src.rag_chain import get_rag_chain, generate_qcm, generate_fiche

rag_chain = None

def upload_and_index(file):
    global rag_chain
    chunks = ingest(file.name)
    create_vectorstore(chunks)
    rag_chain = get_rag_chain()
    return f"✅ Document indexé avec succès ! {len(chunks)} chunks créés."

def chat(message, history):
    if rag_chain is None:
        return "⚠️ Veuillez d'abord uploader un document PDF."
    result = rag_chain.invoke(message)
    return result
    
def make_qcm():
    if not vectorstore_exists():
        return "⚠️ Veuillez d'abord uploader un document PDF."
    vectorstore = load_vectorstore()
    docs = vectorstore.similarity_search("concepts principaux", k=3)
    context = "\n".join([d.page_content for d in docs])
    return generate_qcm(context)

def make_fiche():
    if not vectorstore_exists():
        return "⚠️ Veuillez d'abord uploader un document PDF."
    vectorstore = load_vectorstore()
    docs = vectorstore.similarity_search("résumé du cours", k=4)
    context = "\n".join([d.page_content for d in docs])
    return generate_fiche(context)

with gr.Blocks(title="ollama-study-bot") as app:
    gr.Markdown("# 📚 ollama-study-bot\nAssistant de révision 100% local")

    with gr.Tab("📄 Upload"):
        file_input = gr.File(label="Uploader votre cours PDF", file_types=[".pdf"])
        upload_btn = gr.Button("Indexer le document")
        upload_output = gr.Textbox(label="Statut")
        upload_btn.click(upload_and_index, inputs=file_input, outputs=upload_output)

    with gr.Tab("💬 Chat"):
        chatbot = gr.ChatInterface(fn=chat)

    with gr.Tab("📝 QCM"):
        qcm_btn = gr.Button("Générer un QCM")
        qcm_output = gr.Textbox(label="QCM généré", lines=20)
        qcm_btn.click(make_qcm, outputs=qcm_output)

    with gr.Tab("🗂️ Fiche de révision"):
        fiche_btn = gr.Button("Générer la fiche")
        fiche_output = gr.Textbox(label="Fiche générée", lines=20)
        fiche_btn.click(make_fiche, outputs=fiche_output)
    with gr.Blocks(title="ollama-study-bot", theme=gr.themes.Soft()) as app:
    gr.Markdown("""
    # 📚 ollama-study-bot
    > Assistant de révision 100% local — Powered by Mistral + FAISS
    
    **Comment utiliser :**
    1. 📄 Upload ton cours PDF
    2. 💬 Pose tes questions
    3. 📝 Génère un QCM ou une fiche
    """)

app.launch()