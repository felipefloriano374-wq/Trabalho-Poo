from Professor import Professor

class Professor_pesquisador(Professor):
    def __init__(self, nome, projetos):
        super().__init__(nome)
        self.projetos = projetos

    def calcular_pagamento(self):
        return 5000 + (self.projetos * 2000)
