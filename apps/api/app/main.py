from fastapi import FastAPI

app = FastAPI(title="School SaaS API (Windows)")

@app.get("/health")
def health():
    return {"ok": True, "service": "api", "version": "v0"}
