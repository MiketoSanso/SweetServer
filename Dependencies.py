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
from src.features.reports.application.usecases.GetTransactionsByFiltersUseCase import GetTransactionsByFiltersUseCase
from src.features.reports.application.usecases.GetTransactionsInfoUseCase import GetTransactionsInfoUseCase
from src.features.stock_info.application.usecases.LoadStockItemsUseCase import LoadStockItemsUseCase
from src.features.transactions.application.usecases.AddTransactionUseCase import AddTransactionUseCase
from src.features.transactions.application.usecases.GetWarehousesUseCase import GetWarehousesUseCase
from src.shared.infrastructure.repositories.StockItemsRepository import StockItemsRepository
from src.shared.infrastructure.repositories.TransactionsRepository import TransactionsRepository
from src.shared.infrastructure.Base import Base
from src.shared.infrastructure.Database import Database
from src.shared.infrastructure.repositories.BranchesRepository import BranchesRepository
from src.shared.infrastructure.repositories.IngredientsRepository import IngredientsRepository
from src.shared.infrastructure.repositories.ProductsRepository import ProductsRepository


class Dependencies:
    def __init__(self):
        self.db = Database()
        base = Base()

        self.initialize_data()
        self.initialize_usecases()

    def initialize_data(self):
        self.branches_repo = BranchesRepository(self.db)
        self.ingredients_repo = IngredientsRepository(self.db)
        self.products_repo = ProductsRepository(self.db)
        self.transactions_repo = TransactionsRepository(self.db, self.products_repo)
        self.stock_items_repo = StockItemsRepository(self.db)

    def initialize_usecases(self):
        self.add_branch_usecase = AddBranchUseCase(self.branches_repo)
        self.get_branches_usecase = GetBranchesUseCase(self.branches_repo)

        self.add_product_usecase = AddProductUseCase(self.products_repo, self.ingredients_repo)
        self.get_product_by_id_usecase = GetProductByIdUseCase(self.products_repo)
        self.get_products_data_for_catalog_usecase = GetProductsDataForCatalogUseCase(self.products_repo, self.stock_items_repo)
        self.get_products_usecase = GetProductsUseCase(self.products_repo)
        self.get_stock_items_usecase = GetStockItemsUseCase(self.stock_items_repo, self.branches_repo)

        self.add_ingredient_usecase = AddIngredientUseCase(self.ingredients_repo)
        self.get_ingredients_usecase = GetIngredientsUseCase(self.ingredients_repo)
        self.delete_ingredient_usecase = DeleteIngredientUseCase(self.ingredients_repo)
        self.edit_ingredient_usecase = EditIngredientUseCase(self.ingredients_repo)
        self.get_data_ingredient_by_id_usecase = GetIngredientByIDUseCase(self.ingredients_repo)

        self.get_transactions_info_usecase = GetTransactionsInfoUseCase(self.transactions_repo)
        self.get_transactions_by_filters_usecase = GetTransactionsByFiltersUseCase(
            self.transactions_repo,
            self.branches_repo
        )

        self.load_stock_items_usecase = LoadStockItemsUseCase(
            self.stock_items_repo,
            self.products_repo,
            self.ingredients_repo
        )

        self.add_transaction_usecase = AddTransactionUseCase(
            self.transactions_repo,
            self.stock_items_repo,
            self.branches_repo,
            self.products_repo
        )
        self.get_warehouses_usecase = GetWarehousesUseCase(self.branches_repo)

    def get_add_branch_usecase(self) -> AddBranchUseCase:
        return self.add_branch_usecase

    def get_branches_usecase(self) -> GetBranchesUseCase:
        return self.get_branches_usecase

    def get_add_ingredient_usecase(self) -> AddIngredientUseCase:
        return self.add_ingredient_usecase

    def get_ingredients_usecase(self) -> GetIngredientsUseCase:
        return self.get_ingredients_usecase

    def get_delete_ingredient_usecase(self) -> DeleteIngredientUseCase:
        return self.delete_ingredient_usecase

    def get_edit_ingredient_usecase(self) -> EditIngredientUseCase:
        return self.edit_ingredient_usecase

    def get_data_ingredient_by_id_usecase(self) -> GetIngredientByIDUseCase:
        return self.get_data_ingredient_by_id_usecase
