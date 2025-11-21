from abc import ABC, abstractmethod

class Professor (ABC):
    def __init__(self,nome):
        self.nome = nome

        @abstractmethod
        def calcular_Pagamento(self):
            pass

        