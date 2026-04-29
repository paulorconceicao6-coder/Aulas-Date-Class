import os
from dataclasses import dataclass

def limpar ():
    os.system ("cls || clear")

@dataclass
class Endereço:
    logadouro: str
    numero: str


@dataclass
class Cliente:
    nome: str
    idade: int
    endereco: str

    def mostrar_dados (self):
        print (f"Nome: {self.nome}")
        print (f"Idade: {self.idade}")
        print (f"Endereço: {self.endereco}")
        print (f"Número: {self.numero}")

print ("--- Solicitando Dados do Cliente ---")

# Cliente = Endereço.Cliente ( #Resolver essa Linha
    nome = input("Escreva o seu Nome: "),
    idade = int(input("Escreva a sua Idade: ")),
    endereco = input("Escreva o seu Endereço: "),
    numero = int(input("Escreva o Número da Casa: "))
)

limpar ()

print ("--- Exibindo Resultados ---")

Endereço.cliente.mostrar_dados ()
