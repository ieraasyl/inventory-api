import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Inventory API")
stock_path = Path(__file__).with_name("stock.json")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "environment": os.getenv("APP_ENV", "local")}


@app.get("/stock/{sku}")
def get_stock(sku: str) -> dict[str, str | int]:
    stock = json.loads(stock_path.read_text(encoding="utf-8"))
    if sku not in stock:
        raise HTTPException(status_code=404, detail="SKU not found")
    return {"sku": sku, "quantity": stock[sku]}
