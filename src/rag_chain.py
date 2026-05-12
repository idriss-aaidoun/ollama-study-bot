from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.llm import get_llm
from src.vector_store import load_vectorstore
from src.prompts import RAG_PROMPT, QCM_PROMPT, FICHE_PROMPT

def get_rag_chain():
    llm = get_llm()
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    def format_docs(docs):
        return "\n\n".join([d.page_content for d in docs])

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )
    return chain

def generate_qcm(context: str) -> str:
    llm = get_llm(temperature=0.5)
    chain = QCM_PROMPT | llm | StrOutputParser()
    return chain.invoke({"context": context})

def generate_fiche(context: str) -> str:
    llm = get_llm(temperature=0.2)
    chain = FICHE_PROMPT | llm | StrOutputParser()
    return chain.invoke({"context": context})