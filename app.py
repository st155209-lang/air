from pathlib import Path
import streamlit as st

st.set_page_config(page_title="幻界烽火", layout="wide", initial_sidebar_state="collapsed")
st.markdown(
    """
    <style>
      header, footer, #MainMenu {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {display: block; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

BASE = Path(__file__).parent
if (BASE / "static" / "index.html").is_file():
    # 遊戲由瀏覽器直接載入靜態檔，不經過 Streamlit 訊息通道。
    # 若 iframe 被擋住，下面的連結可直接全頁開啟，不會只剩黑畫面。
    st.markdown("[▶ 若畫面全黑，點這裡直接開啟遊戲](/app/static/index.html)")
    if hasattr(st, "iframe"):
        st.iframe("/app/static/index.html", height=920)
    else:
        import streamlit.components.v1 as components
        components.iframe("/app/static/index.html", height=920, scrolling=False)
else:
    st.error("找不到 static/index.html：請確認 static 資料夾已上傳到 repo 根目錄，且檔名是 index.html（要有副檔名）。")
    st.write("目前 repo 根目錄檔案：", sorted(p.name for p in BASE.iterdir()))
