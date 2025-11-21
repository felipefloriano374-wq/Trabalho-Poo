from Professor import Professor

class Professor_horista(Professor):
    def __init__(self, nome, horas):
        super().__init__(nome)
        self.horas = horas

    def calcular_pagamento(self):
        horas_validas = min(self.horas, 160)
        return horas_validas * 85
