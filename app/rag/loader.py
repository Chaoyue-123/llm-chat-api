from langchain_community.document_loaders import PyPDFLoader

def load_pdf(path: str):
    """加载PDF文件"""
    loader = PyPDFLoader(path)
    documents = loader.load()
    return documents