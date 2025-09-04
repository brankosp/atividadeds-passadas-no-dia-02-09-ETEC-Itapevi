#PEDIR O NOME DO USÚARIO E MOSTRE O NOME E ULTIMO NOME
# AUTOR: Kaique Sousa
# DATA 02/09/2025  
# Solicita o nome do usuário


nome = input("Digite seu nome completo: ")

nomeok = nome.split()# Separa o nome em partes usando espaço como separador

print(f"Seu primeiro nome é: {nomeok[0]} \n Seu ultimo nome é: {nomeok[-1]} ")# Exibe o primeiro e o ultimo nome