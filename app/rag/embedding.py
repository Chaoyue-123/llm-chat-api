from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embedding():

    embedding = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-zh"
    )
    return embedding