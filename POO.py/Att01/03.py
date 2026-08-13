"""
Escreva um programa que receba o salário de um funcionário e mostre o resultado do novo 
salário com reajuste de 15%. 
"""
reajuste = 15/100
salario = float(input("Digite seu salário: "))

salarioNovo = reajuste * salario
salarioNovo = salarioNovo + salario 

print(salarioNovo)
