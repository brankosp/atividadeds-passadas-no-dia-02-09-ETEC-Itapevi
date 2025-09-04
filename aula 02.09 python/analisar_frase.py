# USUÁRIO DIGITE UMA FRASE E ME FALE QUANTAS LETRAS, QUAL POSIÇÃO DO PRIMEIRO E ULTIMA LETRA
#AUTOR: Kaique Sousa
#DATA: 02/09/2025


frase = input("Digite uma frase: ")# onde o usuario vai digitar 


letras = len(frase)# Obtém a quantidade de letras

# Obtém a posição do primeiro e último caractere
posicao_primeiro = 0
posicao_ultimo = letras - 1

# Exibe os resultados
print(f"Quantidade de letras: {letras}")
print(f"Posição do primeiro caractere: {posicao_primeiro}")
print(f"Posição do último caractere: {posicao_ultimo}")