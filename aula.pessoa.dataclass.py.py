import os
from dataclasses import dataclass

os.system ("cls")

@dataclass
class Pessoa:
    nome: str
    idade: int

@dataclass
class Sobrenome:
    sobrenome: str

# Usando uma Classe

pessoa1 = Pessoa ("Marta", 20)
sobrenome1 = Sobrenome ("Silva")

print (f'''Nome Completo: {pessoa1.nome} {sobrenome1.sobrenome}.
Idade {pessoa1.idade}''')