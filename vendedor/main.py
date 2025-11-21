from VendedorJunior import VendedorJunior
from VendedorSenior import VendedorSenior
from gerente import gerente

# Exemplos
junior = VendedorJunior("Carlos", 8000)
senior = VendedorSenior("Marcos", 15000)
gerente = gerente("Patrícia", 30000)

print(f"Pagamento Júnior: R$ {junior.calcular_pagamento():.2f}")
print(f"Pagamento Sênior: R$ {senior.calcular_pagamento():.2f}")
print(f"Pagamento Gerente: R$ {gerente.calcular_pagamento():.2f}")
