from langchain_huggingface import HuggingFaceEmbeddings
import os

os.environ['HF_HOME'] = 'F:/GenAI/Hugging_Face_Library/ChatModel/huggingface_cache'

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "Dhaka is the capital of Bangladesh",
    "Delhi is the capital of India",
    "Islamabad is the capital of Pakistan"
]

result = embedding_model.embed_documents(documents)

print(result)
