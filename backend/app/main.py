from fastapi import FastAPI

app = FastAPI(
    title="QPapers API",
    description="College Question Paper Management Platform API",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "healthy"}