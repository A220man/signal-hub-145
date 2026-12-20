from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="signal-hub-145 API", version="0.1.0")

@app.get("/health", response_class=JSONResponse)
async def health():
    return JSONResponse({"status": "ok"}, status_code=200)

@app.post("/api/v1/bots")
async def register_bot():
    return JSONResponse({"status": "bot registered"}, status_code=201)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
