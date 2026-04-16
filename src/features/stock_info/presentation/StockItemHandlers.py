from fastapi import APIRouter, Depends

import fastapi_deps
from src.features.products.application.usecases.GetStockItemsUseCase import (
    GetStockItemsUseCase,
)
from src.features.stock_info.application.usecases.LoadStockItemsUseCase import (
    LoadStockItemsUseCase,
)
from src.shared.application.dtos.ProcessDTO import ProcessDTO

router = APIRouter()


@router.get("/stock_items?branch_id=1&warehouse_id=1", response_model=ProcessDTO)
def get_items(
    branch_id: int,
    warehouse_id: int,
    usecase: LoadStockItemsUseCase = Depends(fastapi_deps.get_load_stock_items_usecase),
):
    result = usecase.execute(branch_id, warehouse_id)
    return result


@router.get("/stock_items/{product_id}", response_model=ProcessDTO)
def get_items_a(
    product_id: int,
    usecase: GetStockItemsUseCase = Depends(fastapi_deps.get_stock_items_usecase),
):
    result = usecase.execute(product_id)
    return result
