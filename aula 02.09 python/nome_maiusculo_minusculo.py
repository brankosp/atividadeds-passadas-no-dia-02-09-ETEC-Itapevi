#PEDIR O NOME DO USÚARIO E MOSTRE O NOME EM MAIUSCULA, MINUSCULA, E A QUANTIDADE DE LETRAS E CARACTERES
# AUTOR: Kaique Sousa
# DATA 02/09/2025


nome = input("Digite seu nome: ")# Solicita o nome do usuário


print("Nome em maiúsculas:", nome.upper())# Exibe o nome em letras maiúsculas


print("Nome em minúsculas:", nome.lower()) #Exibe o nome em letras minúsculas


print("Quantidade de letras (sem espaços):", len(nome.replace(" ", "")))# Exibe a quantidade de letras, desconsiderando espaços


print("Quantidade de caracteres (com espaços):", len(nome))# Exibe a quantidade de caracteres, incluindo espaços


nomee = nome.split()# Separa o nome em partes usando espaço como separador
print(f"Seu primeiro nome é: {nomee[0]} e ele tem {len(nomee[0])} letras.")# Exibe o primeiro nome 
