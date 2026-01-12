from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from openai_client import chat_stream

app = FastAPI()
templates = Jinja2Templates(directory="templates")
conversations = {}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat", response_class=HTMLResponse)
async def chat(request: Request, message: str = Form(...)):
    session_id = request.client.host
    if session_id not in conversations:
        conversations[session_id] = []
    
    conversations[session_id].append({"role": "user", "content": message})
    
    async def generate():
        full_response = ""
        for chunk in chat_stream(conversations[session_id]):
            if chunk.choices[0].delta.content:
                full_response += chunk.choices[0].delta.content
        conversations[session_id].append({"role": "assistant", "content": full_response})
        import html
        yield f'<div class="msg assistant" data-raw="{html.escape(full_response)}"></div>'
    
    return StreamingResponse(generate(), media_type="text/html")

@app.post("/clear", response_class=HTMLResponse)
async def clear(request: Request):
    session_id = request.client.host
    conversations[session_id] = []
    return ""
