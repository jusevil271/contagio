"""
CONTAGIO — servidor mínimo.

Sirve static/index.html, que contiene toda la simulación (Canvas 2D + JS puro,
sin librerías). Sin base de datos, sin API más allá de servir el estático.
Solo localhost, sin datos de alumnado ni del centro (ver PROYECTO_CONTAGIO.md,
principio de privacidad).
"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="CONTAGIO")


@app.get("/")
def index() -> FileResponse:
    return FileResponse(BASE_DIR / "static" / "index.html")


app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8022)
