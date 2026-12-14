from fastapi import FastAPI

from app.routers import books

app = FastAPI(
    title="Library Search API",
    description="Search books with path and query parameters",
    version="0.1.0",
)

app.include_router(books.router)


@app.get("/")
def root():
    return {"app": "Library Search API", "docs": "/docs"}
