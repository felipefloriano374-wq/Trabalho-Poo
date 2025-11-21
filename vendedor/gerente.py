from funcionario import Funcionario

class gerente (Funcionario):
    def __init__(self, nome, vendas_equipe):
        self.vendas_equipe = vendas_equipe
        super().__init__(nome)

    def calcular_pagamento(self):
        salario_fixo = 3000
        comissao = self.vendas_equipe * 0.02
        return salario_fixo + comissao