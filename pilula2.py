import random
#entrada
cotacao = float(input("Digite a atual cotação do dólar: "))
#processamento
variacao = random.uniform(-0.015, 0.015)
nova_cotacao = cotacao * (1 + variacao)
#saida
print (f"Variação simulada: {variacao:.3%}")
print (f"Nova cotação: R$ {nova_cotacao:.4f}")
