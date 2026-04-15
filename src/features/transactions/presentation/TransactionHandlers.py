from fastapi import APIRouter, Depends

import fastapi_deps
from src.features.products.application.dtos.ProductCreateDTO import ProductCreateDTO
from src.features.products.application.usecases.AddProductUseCase import (
    AddProductUseCase,
)
from src.features.products.application.usecases.GetProductByIdUseCase import (
    GetProductByIdUseCase,
)
from src.features.products.application.usecases.GetProductsUseCase import (
    GetProductsUseCase,
)
from src.features.products.application.usecases.GetStockItemsUseCase import (
    GetStockItemsUseCase,
)
from src.features.reports.application.dtos.TransactionFiltersDTO import TransactionFiltersDTO
from src.features.reports.application.usecases.GetTransactionsByFiltersUseCase import GetTransactionsByFiltersUseCase
from src.features.reports.application.usecases.GetTransactionsInfoUseCase import GetTransactionsInfoUseCase
from src.features.transactions.application.dtos.TransactionDisplayDTO import TransactionDisplayDTO
from src.features.transactions.application.usecases.AddTransactionUseCase import AddTransactionUseCase
from src.shared.application.dtos.ProcessDTO import ProcessDTO

router = APIRouter()


@router.post("/transactions", response_model=ProcessDTO)
def add(
    transactions_data: TransactionDisplayDTO,
    usecase: AddTransactionUseCase = Depends(fastapi_deps.get_add_transaction_usecase),
):
    result = usecase.execute(transactions_data)
    return result

@router.get("/transactions/get_info", response_model=ProcessDTO)
def get_info(
        usecase: GetTransactionsInfoUseCase = Depends(fastapi_deps.get_transactions_info_usecase)
):
    result = usecase.execute()
    return result

@router.get("/transactions", response_model=ProcessDTO)
def get(
        filters_data: TransactionFiltersDTO,
        usecase: GetTransactionsByFiltersUseCase = Depends(fastapi_deps.get_transactions_by_filters_usecase),
):
    result = usecase.execute(filters_data)
    return result

