import os
from dataclasses import dataclass

def limpar ():
    os.system ("cls || clear")

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str
    
    # Usando uma Classe

print ("--- Solicitando Dados do Cliente ---")

cliente = Cliente(
    nome = input("Escreva o seu Nome: "),
    email = input("Escreva o seu Email: "),
    telefone = input("Escreva o seu Telefone: ")
)

limpar ()

print ("--- Exibindo Resultados ---")
print (f"\nNome Completo: {cliente.nome}")
print (f"Email: {cliente.email}")
print (f"Telefone: {cliente.telefone}")

