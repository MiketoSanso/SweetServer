from fastapi import APIRouter, Depends

import fastapi_deps
from src.features.ingredients.application.dtos.IngredientCreateDTO import (
    IngredientCreateDTO,
)
from src.features.ingredients.application.usecases.AddIngredientUseCase import (
    AddIngredientUseCase,
)
from src.features.ingredients.application.usecases.DeleteIngredientUseCase import (
    DeleteIngredientUseCase,
)
from src.features.ingredients.application.usecases.GetIngredientByIdUseCase import (
    GetIngredientByIDUseCase,
)
from src.features.ingredients.application.usecases.GetIngredientsUseCase import (
    GetIngredientsUseCase,
)
from src.shared.application.dtos.ProcessDTO import ProcessDTO

router = APIRouter()


@router.post("/ingredients", response_model=ProcessDTO)
def add(
    ingredient_data: IngredientCreateDTO,
    usecase: AddIngredientUseCase = Depends(fastapi_deps.get_add_ingredient_usecase),
):
    result = usecase.execute(ingredient_data)
    return result


@router.delete("/ingredients/{id}", response_model=ProcessDTO)
def delete(
    id: int,
    usecase: DeleteIngredientUseCase = Depends(
        fastapi_deps.get_delete_ingredient_usecase
    ),
):
    result = usecase.execute(id)
    return result


@router.put("/ingredients/{id}")
def edit_by_id(
    id: int,
    ingredient_data: IngredientCreateDTO,
    usecase: DeleteIngredientUseCase = Depends(
        fastapi_deps.get_edit_ingredient_usecase
    ),
):
    result = usecase.execute(id, ingredient_data)
    return result


@router.get("/ingredients", response_model=ProcessDTO)
def get_all(
    usecase: GetIngredientsUseCase = Depends(fastapi_deps.get_ingredients_usecase),
):
    result = usecase.execute()
    return result


@router.get("/ingredients/{id}", response_model=ProcessDTO)
def get_by_id(
    id: int,
    usecase: GetIngredientByIDUseCase = Depends(
        fastapi_deps.get_data_ingredient_by_id_usecase
    ),
):
    result = usecase.execute(id)
    return result
