import streamlit as st

st.set_page_config(
    page_title="대시보드 홈",
    page_icon="🏠",
    layout="centered",
)

st.title("🏠 대시보드 홈")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.page_link("pages/1_📈_주식_대시보드.py", label="📈 주식 대시보드", icon="📈")
    st.caption("10개 주요 종목의 실시간 주가, 차트, 등락률 비교")

with col2:
    st.page_link("pages/2_🤖_Gemini_챗봇.py", label="🤖 Gemini 챗봇", icon="🤖")
    st.caption("Google Gemini API 기반 멀티턴 AI 챗봇")

st.markdown("---")
st.caption("Streamlit Community Cloud 배포 버전")
