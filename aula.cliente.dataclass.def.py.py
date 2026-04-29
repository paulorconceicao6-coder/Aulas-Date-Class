import os
from dataclasses import dataclass

def limpar ():
    os.system ("cls || clear")

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str
    
    def mostrar_dados (self): # Self é para aparecer do jeito que você escreveu.
        print (f"\nNome Completo: {self.nome}")
        print (f"Email: {self.email}")
        print (f"Telefone: {self.telefone}")


    # Usando uma Classe

print ("--- Solicitando Dados do Cliente ---")

cliente = Cliente(
    nome = input("Escreva o seu Nome: "),
    email = input("Escreva o seu Email: "),
    telefone = input("Escreva o seu Telefone: ")
)

limpar ()

print ("> Exibindo Resultados <")

cliente.mostrar_dados ()


