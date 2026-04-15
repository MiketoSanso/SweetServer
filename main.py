import os
from contextlib import asynccontextmanager

from pathlib import Path

from fastapi import FastAPI

from src.features.branches.presentation import BranchHandlers
from src.features.ingredients.presentation import IngredientHandlers
from src.features.products.presentation import ProductHandlers
from src.features.stock_info.presentation import StockItemHandlers
from src.features.transactions.presentation import TransactionHandlers

os.environ['PROJECT_ROOT'] = str(Path(__file__).parent)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title="Sweet Server",
    description="API for Sweet System",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(BranchHandlers.router)
app.include_router(IngredientHandlers.router)
app.include_router(ProductHandlers.router)
app.include_router(TransactionHandlers.router)
app.include_router(StockItemHandlers.router)