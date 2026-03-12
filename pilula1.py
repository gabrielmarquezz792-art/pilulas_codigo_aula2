import math as m 
#entradas
assinantes = int(input('Digite o número atual de assinantes: '))
mensalidade = float(input('Digite o valor da mensalidade: '))
taxa = float(input('Digite a taxa mensal de crescimento em porcentagem: '))/100
meses = int(input('Digite quantos serão os meses: '))
#processamento
assinantes_finais = assinantes * m.pow((1+taxa), meses)
receita_final = assinantes_finais * mensalidade
#saída
print (f"Assinantes estimados: {assinantes_finais:.0f}\nReceita mensal estimada R$: {receita_final:.2f}")
