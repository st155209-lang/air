# 幻界烽火（GitHub Pages + Streamlit 同一個 repo）

## 上傳前核對清單（repo 根目錄應該長這樣，少一個都先停）
- `index.html`（GitHub Pages 用，要有副檔名）
- `static/index.html`（Streamlit 用，和上面是同一份遊戲）
- `app.py`
- `requirements.txt`（要有副檔名）
- `.streamlit/config.toml`（隱藏資料夾，最容易漏，見下）
- `.nojekyll`

舊的無副檔名 `index`、`requirements` 請刪掉，避免混淆。

## 最容易漏的一步：.streamlit/config.toml
`.streamlit` 是隱藏資料夾，拖拉上傳時通常不會被選到，漏了它 Streamlit 靜態服務不會開啟，遊戲就會黑畫面。
最穩的做法是在 GitHub 網頁上建：Add file → Create new file → 檔名輸入 `.streamlit/config.toml`（打斜線會自動建資料夾）→ 貼上：

```toml
[server]
enableStaticServing = true
maxMessageSize = 50

[theme]
base = "dark"
```

## 發布
1. GitHub Pages：Settings → Pages → Branch 選 `main` / `(root)`
2. Streamlit：share.streamlit.io → 選這個 repo，Main file path 填 `app.py` → Deploy

## 若 Streamlit 還是黑畫面
點畫面上方「直接開啟遊戲」連結：能開代表遊戲檔沒問題、是 iframe 嵌入問題；不能開（404）代表 `.streamlit/config.toml` 或 `static/index.html` 沒上傳成功。
