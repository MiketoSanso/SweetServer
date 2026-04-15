from fastapi import APIRouter, Depends

from src.features.branches.application.dtos.BranchCreateDTO import BranchCreateDTO
from src.features.branches.application.usecases.AddBranchUseCase import AddBranchUseCase
from src.features.branches.application.usecases.GetBranchesUseCase import GetBranchesUseCase
from src.shared.application.dtos.ProcessDTO import ProcessDTO
import fastapi_deps

router = APIRouter()

@router.post("/branches/create", response_model=ProcessDTO)
def add_branch(
        branch_data: BranchCreateDTO,
        usecase: AddBranchUseCase = Depends(fastapi_deps.get_add_branch_usecase),
):
    result = usecase.execute(branch_data)
    return result

#@router.post("/branches.delete")
#def delete_branch():
#    return

#@router.post("/branches/change_branch_by_id")
#def change_branch_by_id():
#    return result

@router.get("/branches/get_all", response_model=ProcessDTO)
def get_branches(usecase: GetBranchesUseCase = Depends(fastapi_deps.get_branches_usecase)):
    result = usecase.execute()
    return result

#@router.get("/branches/get_by_id")
#def get_branch_by_id():
#    return result

