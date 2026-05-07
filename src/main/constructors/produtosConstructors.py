from src.controlers.produtoController import ProdutoController
from src.views.viewProduto import ViewProduto


def produtoConstructor(page):
    viewProduto = ViewProduto()
    produtoController = ProdutoController(page,viewProduto)


    return viewProduto