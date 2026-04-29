import os
from dataclasses import dataclass

def limpar ():
    os.system ("cls || clear")

@dataclass
class Fornecedor:
    nome: str
    email: str
    telefone: str
    endereco: str
    
    # Usando uma Classe

print ("--- Solicitando Dados do Cliente ---")

fornecedor = Fornecedor (
    nome = input("\nEscreva o seu Nome: "),
    email = input("Escreva o seu Email: "),
    telefone = input("Escreva o seu Telefone: "),
    endereco = input("Escreva o seu Endereço: ")
)


limpar ()

print ("--- Exibindo Resultados ---")

print (f"\nFornecedopr: {fornecedor.nome}")
print (f"E-mail: {fornecedor.email}.")
print (f"Telefone: {fornecedor.telefone}.")
print (f"Endereço: {fornecedor.endereco}.")