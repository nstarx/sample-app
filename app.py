import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

BASE_PATH = os.environ.get("BASE_PATH", "")

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sample App</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:system-ui,sans-serif; background:#0f1117; color:#e4e4e7; min-height:100vh;
  display:flex; align-items:center; justify-content:center; }}
.card {{ background:#1a1d27; border:1px solid #2a2d3a; border-radius:12px; padding:2.5rem;
  max-width:480px; text-align:center; }}
h1 {{ font-size:1.5rem; margin-bottom:0.5rem; }}
p {{ color:#8b8d98; font-size:0.9rem; margin-bottom:1rem; line-height:1.5; }}
code {{ background:rgba(99,102,241,0.1); color:#818cf8; padding:0.15rem 0.4rem; border-radius:4px;
  font-size:0.85rem; }}
.status {{ color:#22c55e; font-weight:600; }}
</style>
</head>
<body>
<div class="card">
  <h1>Sample App</h1>
  <p class="status">Running</p>
  <p>Serving at base path: <code>{BASE_PATH or "/"}</code></p>
  <p>This is a dummy app deployed via the NStarX self-service platform.</p>
</div>
</body>
</html>"""


@app.get("/health")
async def health():
    return {"status": "ok", "base_path": BASE_PATH}
