from funcionario import Funcionario

class VendedorJunior(Funcionario):
    def __init__(self, nome, vendas):
        super().__init__(nome)
        self.vendas = vendas
    
    def calcular_pagamento(self):
        return self.vendas * 0.05
