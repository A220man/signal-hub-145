from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="signal-hub-145 API", version="0.1.0")

# In-memory bot store
_bots: dict = {}


@app.get("/health", response_class=JSONResponse)
async def health():
    return JSONResponse({"status": "ok"}, status_code=200)


@app.post("/api/v1/bots")
async def register_bot():
    global _bots
    # Generate a simple ID based on current count
    bot_id = str(len(_bots) + 1)
    _bots[bot_id] = {"id": bot_id, "status": "registered"}
    return JSONResponse({"status": "bot registered", "bot_id": bot_id}, status_code=201)


@app.get("/api/v1/bots")
async def list_bots():
    return JSONResponse({"bots": list(_bots.values())}, status_code=200)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

@app.get("/api/v1/bots/{bot_id}")
async def get_bot(bot_id: str):
    """Retrieve a specific bot by ID."""
    bot = _bots.get(bot_id)
    if bot is None:
        return JSONResponse({"error": "bot not found"}, status_code=404)
    return JSONResponse({"bot": bot}, status_code=200)
