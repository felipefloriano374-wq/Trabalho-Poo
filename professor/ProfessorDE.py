from Professor import Professor

class ProfessorDE(Professor):
    def __init__(self, nome, titulacao):
        super().__init__(nome)
        self.titulacao = titulacao

    def calcular_pagamento(self):
        return 8000 + 1500
