

class Sala:

    def __init__(self,numeroSala:int,andar:int):
        self.__numeroSala = numeroSala
        self.__andar = andar

    @property
    def numeroSala(self):
        return self.__numeroSala

    @property
    def andar(self):
        return self.__andar

    def __eq__(self, other):
        return self.__numeroSala == other.numeroSala

    def sala(self):
        return {
            "numeroSala": self.__numeroSala,
            "andar": self.__andar,
        }