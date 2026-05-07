from src.infraestrutura.services.geradorId import GeradorID
from src.model.entities.produto import Produto
from src.model.DAO.produtosDAO import ProdutosDAO

class ProdutoController:

    def __init__(self):
        self.dao=ProdutosDAO()


    def cadastrarProduto(self,nome:str,marca:str,valor:int,idFornecedor:int):
        idProd = int=GeradorID(r"/src/infraestrutura/database\produtos.json", "idProd").idGerado

        p = Produto(idProd,nome,marca,idFornecedor,valor)
        self.dao.addProd(p.produto())

    def listarProdutos(self):
        return self.dao.viewList()

    def buscarProdutoID(self,id:int):
        try:
            return self.dao.searchById(id)
        except:
            print("sei la, deu erro ao procurar, deve ser isso, pelo ID")



if __name__ == '__main__':
    p=ProdutoController()
    # p.cadastrarProduto("Feijao", "Janjao",10,1)
    print(p.buscarProdutoID(2))