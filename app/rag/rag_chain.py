from app.prompts import RAG_PROMPT
def rag_answer(question,retriever,llm):

    docs = retriever.invoke(question)

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = RAG_PROMPT.format(
        context=context,
        question=question
    )

    answer = llm.chat([
        {
        "role":"user",
        "content":prompt
        }
    ])
    sources = []

    for doc in docs:
        sources.append(
            {
                "page": doc.metadata.get("page", 0),
                "content": doc.page_content
            }
        )
        
    return {
        "answer":answer,
        "sources":docs
    }