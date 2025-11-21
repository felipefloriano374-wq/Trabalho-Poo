from Professor_horista import Professor_horista
from ProfessorDE import ProfessorDE
from Professor_Pesquisador import Professor_pesquisador

professores = [
    Professor_horista("Carlos", 120),
    ProfessorDE("Mariana", "doutora"),
    Professor_pesquisador("Roberto", 3)
]

for p in professores:
    print(f"{p.nome} vai receber: R$ {p.calcular_pagamento():.2f}")
