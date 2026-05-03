import string
caracteres = ''
letras = string.ascii_letters
nums = string.digits
simbs = string.punctuation

caracteres += letras


tamanho = int(input('Digite tamanho da senha: '))
incluir_num = str(input('Incluir números? (Sim)(Não): '))
incluir_simb = str(input('Incluir símbolos? (Sim)(Não): '))

if incluir_num == 'Sim':
    caracteres += nums
if incluir_simb == 'Sim':
    caracteres += simbs

def gerar_senha():
    for i in range(tamanho):
        import random
        caracteres_aleatorio = random.choice(caracteres)
        print(caracteres_aleatorio, end='')
gerar_senha()






    



