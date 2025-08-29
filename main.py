from fastapi import FastAPI
from datetime import UTC, datetime

app = FastAPI()

fake_db = [
    {"title": f"Criando uma aplicação com Django", "date": datetime.now(UTC)},
    {"title": f"Criando uma aplicação com FastAPI", "date": datetime.now(UTC)},
    {"title": f"Criando uma aplicação com Flask", "date": datetime.now(UTC)},
    {"title": f"Criando uma aplicação com Starlett", "date": datetime.now(UTC)},   
]

@app.get("/posts")
def read_posts(skip: int = 0, limit: int = len(fake_db)):
    return fake_db[skip : skip + limit]


@app.get("/posts/{framework}")
def read_framework_posts(framework: str):
    return {
        "posts": [
             {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
             {"title": f"Intercionalizando uma app {framework}", "date": datetime.now(UTC)},
        ]
    }