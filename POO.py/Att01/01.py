import random 

print("Descubra o número que eu gerei aleatoriamente entre 1 e 100.") 

# 1. Escreva o comentário explicando a linha abaixo 
# Gera um número inteiro aleatório entre 1 e 100 e o armazena na variável num_aleatorio
num_aleatorio = random.randint(1, 100) 
chute = int(input("Faça sua tentativa! Digite um numero: ")) 
qtd_chutes = 1 

# 2. Escreva a linha completa do loop (repete enquanto o chute for diferente) 
while chute != num_aleatorio: 
    
    if chute > num_aleatorio: 
        print("O número gerado é MENOR! ") 
    else: 
        print("O número gerado é MAIOR! ") 
     
    chute = int(input("Faça sua tentativa novamente: ")) 
    qtd_chutes += 1
   
print("Parabéns!") 
print(f"Quantidade de chutes: {qtd_chutes}")