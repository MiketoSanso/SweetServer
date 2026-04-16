from fastapi import APIRouter, Depends

import fastapi_deps
from src.features.branches.application.dtos.BranchCreateDTO import BranchCreateDTO
from src.features.branches.application.usecases.AddBranchUseCase import AddBranchUseCase
from src.features.branches.application.usecases.GetBranchesUseCase import (
    GetBranchesUseCase,
)
from src.features.transactions.application.usecases.GetWarehousesUseCase import (
    GetWarehousesUseCase,
)
from src.shared.application.dtos.ProcessDTO import ProcessDTO

router = APIRouter()


@router.post("/branches", response_model=ProcessDTO)
def add(
    branch_data: BranchCreateDTO,
    usecase: AddBranchUseCase = Depends(fastapi_deps.get_add_branch_usecase),
):
    result = usecase.execute(branch_data)
    return result


# @router.post("/branches/delete")
# def delete():
#    return

# @router.post("/branches/edit_by_id")
# def edit_by_id():
#    return result


@router.get("/branches", response_model=ProcessDTO)
def get_all(usecase: GetBranchesUseCase = Depends(fastapi_deps.get_branches_usecase)):
    result = usecase.execute()
    return result


# @router.get("/branches/get_by_id")
# def get_by_id():
#    return result


@router.get("/branches/get_warehouses/{branch_id}", response_model=ProcessDTO)
def get_warehouses(
    branch_id: int,
    usecase: GetWarehousesUseCase = Depends(fastapi_deps.get_warehouses_usecase),
):
    result = usecase.execute(branch_id)
    return result
