#Escreva um algoritmo em Python que recebe seu nome e sobrenome, depois de ler as informações mostra na tela o sobrenome e depois o nome.

nome_sobrenome = input("Digite seu nome e sobrenome: ")

print(f"Olá, {nome_sobrenome} seja bem-vinda(o)")


#Escreva um algoritmo que recebe o nome de uma pessoa e seu ano de nascimento. 
#Seu algoritmo deverá mostrar na tela o nome da pessoa e a idade que ele tem ou terá até o fim de 2024.

nome = input("Digite seu nome: ")
anoNasc = int(input("Digite seu ano de nascimento: "))
idade = 2026 - anoNasc

print(f"Olá, {nome}, você tem (ou terá) {idade} anos")


#Escreva um algoritmo em Python que recebe dois números inteiros e exibe: a soma desses dois números, a multiplicação, a divisão inteira e o resto da divisão inteira.

n1 = int(input("Digite o 1° número: "))
n2 = int(input("Digite o 2° número: "))

print(f"Soma: {n1 + n2} \nMultiplicação: {n1 * n2} \nDivisão inteira: {n1 / n2} \nResto da divisão inteira: {n1 % n2}")


#5. Escreva um algoritmo que recebe um número x e y e imprime x^y. Lembre-se que ∗∗ representa a potência entre dois números em Python

x = float(input("Digite um número: "))
y = float(input("Digite o número da potência: "))

print(f"A potência de {x} elevado a {y} é: {x ** y}")


#6. Escreva um algoritmo que calcula a área e o perímetro do círculo, use 3.141592 como valor de π.
#A área é dada por A=pi.r^2, perímetro é C=2.pi.r)

pi = 3.141592
r = float(input("Digite o raio do círculo: "))
area = pi * (r ** 2)
per = 2 * pi * r

print(f"A área do círculo é: {area} \nO perímetro é: {per}")


#7. Sua tarefa é desenvolver um algoritmo que recebe um número inteiro de 0 a 99 e imprime o dígito das dezenas e o dígito das unidades desse número.
























