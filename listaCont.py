
#7. desenvolver um algoritmo que recebe um número inteiro de 0 a 99 e imprime o dígito das dezenas e o dígito das unidades desse número.

num = int(input("Digite um número de 0 a 99: "))
digDez = num // 10
digUnid = num % 10
print(f"O número {num} tem o dígito de dezena {digDez} e o dígito de unidade {digUnid}")

#8. Uma pessoa tem em seu guarda roupa x camisas, y calças e z pares de sapato. Escreva um algoritmo que calcula de quantas maneiras diferentes ele pode se vestir.
#Seu algoritmo deverá ler o número de camisas, o número de calças e o número de pares de sapato.

camisas = int(input("Quantas camisas você tem? "))
calcas = int(input("Quantas calças você tem? "))
paresSapatos = int(input("Quantos pares de sapato você tem? "))

print(f"Você tem {camisas * calcas * paresSapatos} maneiras diferentes de se vestir")

#9. Dados o preço de um produto e um percentual de desconto, escreva um algoritmo que calcula e mostra o valor do desconto e o novo preço do produto dado o percentual.
#E se, ao invés de um desconto, fosse um aumento. O que muda no seu algoritmo?

preco = float(input("Digite o preço do produto: "))
porcentagem = int(input("Digite a porcentagem de desconto: "))
desconto =  (preco / 100) * porcentagem

print(f"O preço com {porcentagem}% de desconto fica R${preco - desconto}")
print(f"Caso deseja aumentar {porcentagem}% o valor fica R${preco + desconto}")

#10. Escreva um algoritmo que calcula a velocidade média em m/s e em km/h de um corredor, seu algoritmo recebe como dados de entrada a distância em metros e o tempo em segundos.

distancia = float(input("Qual foi a distância em metros: "))
tempo = float(input("Qual foi a tempo em segundos: "))
velMediaMS = distancia / tempo

print(f"A velocidade média em m/s é: {distancia / tempo} e em km/h é: {(distancia / tempo) / 3,6}")


#11. Você deverá escrever um algoritmo que recebe 2 números reais representando os salários antes e depois do aumento e
#deverá calcular e exibir o percentual de aumento que João obteve.

salarioAntigo = float(input("DIgite o salário de João antes do aumento: "))
salarioAtual = float(input("DIgite salário de João depois do aumento: "))
porcentagemAumento = ((salarioAtual - salarioAntigo) / salarioAntigo) * 100

print(f"João teve um aumento de {porcentagemAumento}%")


#12. O RM de um aluno da FIAP é composto por 5 dígitos. Sua tarefa é escrever um algoritmo que recebe um RM e retorna a somatória de todos os dígitos do RM.
#Por exemplo, suponha que o aluno tenha o RM 56395, seu algoritmo deverá imprimir como saída 28 = 5 + 6 + 3 + 9 + 5. Dica: realize várias divisões e restos de divisões por 10.

rm = int(input("Digite o RM de 5 dígitos: "))

d1 = rm % 10
d2 = (rm // 10) % 10
d3 = (rm // 100) % 10
d4 = (rm // 1000) % 10
d5 = (rm // 10000) % 10

print(f"A soma dos dígitos do RM {rm} é: {d1 + d2 + d3 + d4 + d5}")
print(f"Cálculo: {d5} + {d4} + {d3} + {d2} + {d1} = {d1 + d2 + d3 + d4 + d5}")


#13. Uma disciplina da faculdade possui 3 tipos de avaliações: NAC, AM e PS. A média da disciplina é calculada de forma ponderada, onde a NAC tem peso 2, o AM peso 3 e a PS peso 5.
#Escreva um algoritmo que calcula a média da disciplina, seu algoritmo deverá receber as três notas (NAC, AM e PS) e deverá imprimir o valor da média.
#MEDIA = (2 ∗ NAC + 3 ∗ AM + 5 ∗ P S)/10

notaANC = float(input("Digite a nota NAC: "))
notaAM = float(input("Digite a nota AM: "))
notaPS = float(input("Digite a nota PS: "))
media = ((2 * notaANC) + (3 * notaAM) + (5 * notaPS)) / 10

print(f"O valor da média é: {media}")

#14. As casas de São Paulo estão recebendo o carnê do IPTU com duas opções de pagamento: à vista ou em 10 vezes.
#Sua tarefa é desenvolver um programa/algoritmo onde o usuário informa (digita) o valor total à vista e o valor de cada parcela.
#Seu programa imprime o desconto em percentual dado pela prefeitura para pagamento à vista.

valorTotal = float(input("Digite o valor total à vista: "))
valorParcela = float(input("Digite o valor de cada parcela: "))
valorTotalParcelado =  valorParcela * 10
valorDesc = ((valorTotalParcelado - valorTotalParcelado) / valorTotalParcelado) * 100

print(f"O desconto em percentual dado pela prefeitura para pagamento à vista é: {valorDesc}")


