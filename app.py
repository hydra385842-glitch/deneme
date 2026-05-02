import streamlit as st
import os
import base64

st.set_page_config(
    page_title="TRUVA — Üç Bin Yılın Hikâyesi",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
#MainMenu,header,footer,
[data-testid="stToolbar"],[data-testid="stDecoration"],
[data-testid="stStatusWidget"],[data-testid="stHeader"],
[data-testid="stSidebar"],.stDeployButton,.stAppDeployButton{
    display:none !important;
}
html,body,.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.main,.block-container,
[data-testid="stVerticalBlock"],.element-container{
    margin:0 !important;padding:0 !important;
    background:#09090b !important;
    width:100vw !important;max-width:100vw !important;
    overflow:hidden !important;
}
</style>
""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "truva.html")
with open(html_path, "rb") as f:
    raw = f.read()

b64 = base64.b64encode(raw).decode("ascii")

st.markdown(
    f'<iframe src="data:text/html;base64,{b64}" '
    f'style="position:fixed;top:0;left:0;width:100vw;height:100vh;'
    f'border:none;margin:0;padding:0;z-index:9999;" '
    f'allowfullscreen></iframe>',
    unsafe_allow_html=True,
)
