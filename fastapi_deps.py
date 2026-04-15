from Dependencies import Dependencies
from src.features.branches.application.usecases.AddBranchUseCase import AddBranchUseCase
from src.features.branches.application.usecases.GetBranchesUseCase import GetBranchesUseCase
from src.features.ingredients.application.usecases.AddIngredientUseCase import AddIngredientUseCase
from src.features.ingredients.application.usecases.DeleteIngredientUseCase import DeleteIngredientUseCase
from src.features.ingredients.application.usecases.EditIngredientUseCase import EditIngredientUseCase
from src.features.ingredients.application.usecases.GetIngredientByIdUseCase import GetIngredientByIDUseCase
from src.features.ingredients.application.usecases.GetIngredientsUseCase import GetIngredientsUseCase
from src.features.products.application.usecases.AddProductUseCase import AddProductUseCase
from src.features.products.application.usecases.GetProductByIdUseCase import GetProductByIdUseCase
from src.features.products.application.usecases.GetProductsDataForCatalogUseCase import GetProductsDataForCatalogUseCase
from src.features.products.application.usecases.GetProductsUseCase import GetProductsUseCase
from src.features.products.application.usecases.GetStockItemsUseCase import GetStockItemsUseCase

dependencies = Dependencies()

def get_add_branch_usecase() -> AddBranchUseCase:
    return dependencies.add_branch_usecase

def get_branches_usecase() -> GetBranchesUseCase:
    return dependencies.get_branches_usecase


def get_add_ingredient_usecase() -> AddIngredientUseCase:
    return dependencies.add_ingredient_usecase

def get_ingredients_usecase() -> GetIngredientsUseCase:
    return dependencies.get_ingredients_usecase

def get_delete_ingredient_usecase() -> DeleteIngredientUseCase:
    return dependencies.delete_ingredient_usecase

def get_edit_ingredient_usecase() -> EditIngredientUseCase:
    return dependencies.edit_ingredient_usecase

def get_data_ingredient_by_id_usecase() -> GetIngredientByIDUseCase:
    return dependencies.get_data_ingredient_by_id_usecase


def get_add_product_usecase() -> AddProductUseCase:
    return dependencies.add_product_usecase

def get_products_usecase() -> GetProductsUseCase:
    return dependencies.get_products_usecase

def get_product_by_id_usecase() -> GetProductByIdUseCase:
    return dependencies.get_product_by_id_usecase

def get_stock_items_usecase() -> GetStockItemsUseCase:
    return dependencies.get_stock_items_usecase

def get_products_data_for_catalog_usecase() -> GetProductsDataForCatalogUseCase:
    return dependencies.get_products_data_for_catalog_usecase