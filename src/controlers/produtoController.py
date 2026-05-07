from src.infraestrutura.services.geradorId import GeradorID
from src.model.entities.produto import Produto
from src.model.DAO.produtosDAO import ProdutosDAO
from src.views.viewProduto import ViewProduto

class ProdutoController:

    def __init__(self,page,tela:ViewProduto):
        self.dao = ProdutosDAO()
        self.page = page
        tela.btnCadastrarProduto.on_click=self.handleAddProd
        self.tela = tela


    # def cadastrarProduto(self):
    #     idProd = int=GeradorID(r"/src/infraestrutura/database\produtos.json", "idProd").idGerado
    #
    #     nome = self.tela.nomeProd.value
    #     marca = self.tela.marcaProd.value
    #     valor = self.tela.valorProd.value
    #
    #     p = Produto(idProd,nome,marca,valor)
    #     self.dao.addProd(p.produto())

    def listarProdutos(self):
        return self.dao.viewList()

    def buscarProdutoID(self,id:int):
        try:
            return self.dao.searchById(id)
        except:
            print("sei la, deu erro ao procurar, deve ser isso, pelo ID")

    def handleAddProd(self):
        idProd = int(GeradorID(r"/src/infraestrutura/database\produtos.json", "idProd").idGerado)

        p = Produto(idProd, self.tela.nomeProd.value, self.tela.marcaProd.value, self.tela.valorProd.value)
        self.dao.addProd(p.produto())
