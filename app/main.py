from fastapi import FastAPI, Request
import os

app = FastAPI()

NOTAS_FILE = "/data/notas.txt"

@app.get("/")
async def root():
    notas = []

    if os.path.exists(NOTAS_FILE):
        with open(NOTAS_FILE, "r", encoding="utf-8") as f:
            notas = f.readlines()

    return {
        "mensaje": "API de notas",
        "notas": [n.strip() for n in notas]
    }

@app.post("/nota")
async def guardar_nota(request: Request):

    nota = (await request.body()).decode("utf-8")

    os.makedirs("/data", exist_ok=True)

    with open(NOTAS_FILE, "a", encoding="utf-8") as f:
        f.write(nota + "\n")

    return {
        "mensaje": "Nota guardada",
        "nota": nota
    }