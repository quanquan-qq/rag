from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 初始化向量模型和数据库（使用内存方式）
model = SentenceTransformer("shibing624/text2vec-base-chinese")
paragraphs = []
paragraph_embeddings = []
faiss_index = None

def build_index(paragraph_data):
    global paragraphs, paragraph_embeddings, faiss_index
    paragraphs = paragraph_data
    texts = [p["text"] for p in paragraphs]
    paragraph_embeddings = model.encode(texts, convert_to_numpy=True)
    dim = paragraph_embeddings[0].shape[0]
    faiss_index = faiss.IndexFlatL2(dim)
    faiss_index.add(np.array(paragraph_embeddings))
    print(f"构建了 FAISS 向量库，共计 {len(paragraphs)} 段落")

def rag_qa(user_question):
    global faiss_index
    if faiss_index is None:
        return "请先构建向量检索库（build_index），然后才能回答问题"

    q_embedding = model.encode([user_question])[0].reshape(1, -1)
    D, I = faiss_index.search(q_embedding, k=3)
    related_texts = "\n".join([paragraphs[i]["text"] for i in I[0]])

    prompt = f"""以下是研报相关内容，请根据这些内容简要回答用户的问题。

【用户问题】：{user_question}

【相关内容段落】：
{related_texts}

请用简洁、专业的语言回答：
"""
    from call_llm import extract_info_from_paragraph
    return extract_info_from_paragraph(prompt)
