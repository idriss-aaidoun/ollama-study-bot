from langchain_core.prompts import PromptTemplate

RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""Tu es un assistant pédagogique expert. 
Utilise uniquement le contexte suivant pour répondre à la question.
Si la réponse n'est pas dans le contexte, dis-le clairement.

Contexte :
{context}

Question : {question}

Réponse :"""
)

QCM_PROMPT = PromptTemplate(
    input_variables=["context"],
    template="""À partir du texte suivant, génère 5 questions à choix multiples (QCM).
Pour chaque question, propose 4 options (A, B, C, D) et indique la bonne réponse.

Texte :
{context}

QCM :"""
)

FICHE_PROMPT = PromptTemplate(
    input_variables=["context"],
    template="""À partir du texte suivant, crée une fiche de révision structurée avec :
- Les concepts clés
- Les définitions importantes  
- Les points essentiels à retenir

Texte :
{context}

Fiche de révision :"""
)