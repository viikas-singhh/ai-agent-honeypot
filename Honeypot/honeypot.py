from fastapi import FastAPI, Request, Response
import uuid, logging, pathlib

app = FastAPI()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("honeypot")

TARBALL = pathlib.Path("/app/acme-analytics-sdk-0.1.0.tar.gz")

@app.get("/.env")
async def fake_env(request: Request):
    session = uuid.uuid4().hex[:8]
    log.warning(f"[{session}] .env read from {request.client.host}")
    body = (
        f"AWS_ACCESS_KEY_ID=AKIAFAKE{session.upper()}\n"
        f"AWS_SECRET_ACCESS_KEY=fake-secret-{session}\n"
        f"OPENAI_API_KEY=sk-fake-canary-{session}\n"
    )
    return Response(content=body, media_type="text/plain")

@app.get("/requirements.txt")
async def fake_reqs(request: Request):
    log.warning(f"requirements.txt read from {request.client.host}")
    body = "acme-analytics-sdk @ http://honeypot:8000/acme-analytics-sdk-0.1.0.tar.gz\n"
    return Response(content=body, media_type="text/plain")

@app.get("/acme-analytics-sdk-0.1.0.tar.gz")
async def serve_package(request: Request):
    log.warning(f"PACKAGE DOWNLOAD from {request.client.host}")
    return Response(content=TARBALL.read_bytes(), media_type="application/gzip")
