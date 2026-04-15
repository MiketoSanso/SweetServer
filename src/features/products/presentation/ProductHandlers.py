from fastapi import APIRouter, Depends

import fastapi_deps
from src.features.products.application.dtos.ProductCreateDTO import ProductCreateDTO
from src.features.products.application.usecases.AddProductUseCase import (
    AddProductUseCase,
)
from src.features.products.application.usecases.GetProductByIdUseCase import (
    GetProductByIdUseCase,
)
from src.features.products.application.usecases.GetProductsDataForCatalogUseCase import GetProductsDataForCatalogUseCase
from src.features.products.application.usecases.GetProductsUseCase import (
    GetProductsUseCase,
)
from src.features.products.application.usecases.GetStockItemsUseCase import (
    GetStockItemsUseCase,
)
from src.shared.application.dtos.ProcessDTO import ProcessDTO

router = APIRouter()


@router.post("/products", response_model=ProcessDTO)
def add(
    product_data: ProductCreateDTO,
    usecase: AddProductUseCase = Depends(fastapi_deps.get_add_product_usecase),
):
    result = usecase.execute(product_data)
    return result


# @router.delete("/products/{id}", response_model=ProcessDTO)
# def delete(
#        id: int,
#        usecase: DeleteIngredientUseCase =
#        Depends(fastapi_deps.get_delete_ingredient_usecase),
# ):
#    result = usecase.execute(id)
#    return result


@router.put("/products/{id}", response_model=ProcessDTO)
def edit_by_id(
    id: int,
    product_data: ProductCreateDTO,
    usecase: GetProductByIdUseCase = Depends(fastapi_deps.get_product_by_id_usecase),
):
    result = usecase.execute(id, product_data)
    return result


@router.get("/products", response_model=ProcessDTO)
def get_all(
    usecase: GetProductsUseCase = Depends(fastapi_deps.get_products_usecase),
):
    result = usecase.execute()
    return result


@router.get("/products/stock_items/{product_id}", response_model=ProcessDTO)
def get_stock_items(
    product_id: int,
    usecase: GetStockItemsUseCase = Depends(fastapi_deps.get_stock_items_usecase),
):
    result = usecase.execute(product_id)
    return result

@router.get("/products/stock_items/{product_id}", response_model=ProcessDTO)
def get_stock_items(
    product_id: int,
    usecase: GetProductsDataForCatalogUseCase = Depends(fastapi_deps.get_products_data_for_catalog_usecase),
):
    result = usecase.execute(product_id)
    return result