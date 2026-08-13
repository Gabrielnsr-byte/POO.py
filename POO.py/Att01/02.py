"""Escreva um programa que simule um cofre inteligente com senha numérica (aleatória) entre 1 
e 10. O usuário tem direito a 3 tentativas para acertar. A cada tentativa errada, utilize 
condicionais aninhadas dentro do loop para verificar se o usuário ainda tem tentativas 
restantes e, caso tenha, dar uma dica informando se o número secreto é maior ou menor do 
que o palpite digitado. Caso as tentativas acabem, o programa deve bloquear o acesso ao cofre."""

import random

print("--- Cofre Inteligente ---")
print("Descubra a senha que eu gerei aleatoriamente entre 1 e 10.") 
print("Atenção: Você tem um limite máximo de 3 tentativas.\n")

# Gera um número inteiro aleatório entre 1 e 10 e o armazena na variável
num_aleatorio = random.randint(1, 10) 
qtd_chutes = 1 

# O loop agora controla explicitamente o limite de 3 tentativas
while qtd_chutes <= 3: 
    chute = int(input(f"Tentativa {qtd_chutes}/3 - Digite a senha: ")) 
    
    # Verifica primeiro se o usuário acertou
    if chute == num_aleatorio:
        print("\n✅ Acesso liberado! Cofre aberto.")
        print(f"Você acertou a senha com {qtd_chutes} tentativa(s)!")
        break # Sai do loop, pois o cofre abriu
    
    # Se errou, entra na condicional aninhada pedida no enunciado
    else:
        if qtd_chutes < 3: # Verifica se ainda tem tentativas para dar a dica
            if chute > num_aleatorio: 
                print("❌ Senha incorreta! A senha verdadeira é MENOR.\n") 
            else: 
                print("❌ Senha incorreta! A senha verdadeira é MAIOR.\n") 
        else:
            # Se não tem mais tentativas, bloqueia o cofre
            print("\n🔒 O cofre foi bloqueado! Número máximo de tentativas atingido.")
            print(f"A senha correta era: {num_aleatorio}")
            
    # Incrementa a quantidade de chutes para a próxima rodada
    qtd_chutes += 1