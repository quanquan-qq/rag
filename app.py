import streamlit as st
from parse_pdf import parse_pdf_to_paragraphs
from call_llm import extract_info_from_paragraph
from rag_engine import rag_qa
from rag_engine import build_index
from knowledge_api import search_knowledge

st.title("📈 智能投研分析工具")

uploaded_file = st.file_uploader("上传研报 PDF", type="pdf")
if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())
    paragraphs = parse_pdf_to_paragraphs("temp.pdf")
    st.success(f"共提取 {len(paragraphs)} 段文本")
    
    if st.button("调用大模型提取关键信息"):
        results = [extract_info_from_paragraph(p['text']) for p in paragraphs]
        for idx, res in enumerate(results):
            st.markdown(f"### 段落 {idx+1}")
            st.json(res)
        build_index(paragraphs)

st.markdown("---")
query = st.text_input("🔍 输入问题提问研报内容")
if st.button("提交问题"):
    if query:
        answer = rag_qa(query)
        st.write("📤 回答：", answer)
        st.markdown("### 📚 来自知识库：")
        st.json(search_knowledge(query))
