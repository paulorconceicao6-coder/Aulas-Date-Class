import os
from dataclasses import dataclass

def limpar ():
    os.system ("cls || clear")

@dataclass
class Paciente:
    nome: str
    idade: int
    peso: float
    altura: float
    
    # Usando uma Classe

print ("--- Solicitando Dados do Cliente ---")

paciente = Paciente (
    nome = input("\nEscreva o seu Nome: "),
    idade = int(input("Escreva a sua Idade: ")),
    peso = float(input("Escreva o seu Peso: ")),
    altura = float(input("Escreva a sua Altura: "))
)


limpar ()

print ("--- Exibindo Resultados ---")

print (f"\nPaciente: {paciente.nome}")
print (f"Idade: {paciente.idade}")
print (f"Peso: {paciente.peso} Kg.")
print (f"Altura: {paciente.altura} Metros.")