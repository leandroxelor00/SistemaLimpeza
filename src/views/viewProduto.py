
from flet import *


class ViewProduto(View):

    def __init__(self):
        super().__init__()
        self.nomeProd=TextField(label="Nome",icon=Icons.PERSON,col=7)
        self.marcaProd=TextField(label="Marca",icon=Icons.ADD_BOX,col=7)
        self.valorProd=TextField(label="Valor",prefix="R$",col=3)
        self.btnCadastrarProduto=Button("Add Prod",icon=CupertinoIcons.PLUS,col=3)
        self.nomeFornecedor=TextField(label="Nome do Fornecedor",icon=CupertinoIcons.CUBE_BOX_FILL,col=7)
        self.btnCadastrarFornecedor = Button("Add Fornec.", icon=CupertinoIcons.PLUS, col=3)
        self.route = "/"

    def build(self):
        modalProduto=Container(
            content=Column(
                controls=[
                    ResponsiveRow(controls=[self.nomeProd,self.valorProd], alignment=MainAxisAlignment.SPACE_AROUND),
                    ResponsiveRow(controls=[self.marcaProd, self.btnCadastrarProduto], alignment=MainAxisAlignment.SPACE_AROUND)
                ]
            ),border=Border.all(2,"Black"),height=150,padding=15,
            col={"sm":12,"md":6}
        )

        modalFornecedor=Container(
            content=Column(
                controls=[
                    ResponsiveRow(controls=[self.nomeFornecedor,self.btnCadastrarFornecedor],alignment=MainAxisAlignment.SPACE_AROUND)
                ]
            ),border=Border.all(2,"Black"),height=150,padding=15,
            col={"sm":12,"md":6}
        )

        self.controls=[ResponsiveRow(controls=[modalProduto,modalFornecedor],alignment=MainAxisAlignment.SPACE_BETWEEN)]
        return self.controls


