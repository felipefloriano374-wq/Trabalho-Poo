from funcionario import Funcionario 
class VendedorSenior (Funcionario):
    def __init__(self, nome, vendas):
        self.vendas = vendas
        super().__init__(nome)

    def calcular_pagamento(self):
        comissao = self.vendas * 0.08
        bonus = 0

        if self.vendas > 10000:
            bonus = 500

        return comissao + bonus
       