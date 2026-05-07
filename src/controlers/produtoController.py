from src.infraestrutura.services.geradorId import GeradorID
from src.model.entities.produto import Produto
from src.model.DAO.produtosDAO import ProdutosDAO
from src.views.viewProduto import ViewProduto
from flet import *

class ProdutoController:

    def __init__(self,page,tela:ViewProduto):
        self.dao = ProdutosDAO()
        self.page = page
        tela.btnCadastrarProduto.on_click=self.handleAddProd
        self.tela = tela
        self.listarProdutos()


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
        self.tela.tabelaProduto.rows.clear()
        for produto in self.dao.viewList():
            linhas = DataRow(
                cells=[
                    DataCell(Text(produto["idProd"])),
                    DataCell(Text(produto["nome"])),
                    DataCell(Text(produto["marca"])),
                    DataCell(Text(produto["valor"]))
                ]
            )
            self.tela.tabelaProduto.rows.append(linhas)
        self.page.update()


    def buscarProdutoID(self,id:int):
        try:
            return self.dao.searchById(id)
        except:
            print("sei la, deu erro ao procurar, deve ser isso, pelo ID")

    def handleAddProd(self):

        p = Produto(GeradorID("produtos.json", "idProd").idGerado, self.tela.nomeProd.value, self.tela.marcaProd.value, self.tela.valorProd.value)


        try:
            self.dao.addProd(p.produto())
            self.tela.nomeProd.value = ""
            self.tela.marcaProd.value = ""
            self.tela.valorProd.value = ""
            self.tela.nomeProd.update()
            self.tela.marcaProd.update()
            self.tela.valorProd.update()
            self.listarProdutos()
        except Exception as e:
            print(e)
