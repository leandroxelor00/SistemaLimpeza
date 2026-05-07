import json
from json import JSONDecodeError


class GeradorID:

    def __init__(self,fileDB,atributo):
        self.path = r"C:\Users\leandro.ccmata\PycharmProjects\SistemaLimpeza\src\infraestrutura\database"
        self.fileDB = fileDB
        self.idGerado = None
        try:
            with open(self.path,"r",encoding="utf-8") as file:
                lista = json.load(file)
                listaId = (data[atributo] for data in lista)
                self.idGerado=max(listaId)+1

        except JSONDecodeError as e:
            self.idGerado = 1

if __name__ == '__main__':
    ge = GeradorID(path,"produtos.json",1)
    print(ge.idGerado)