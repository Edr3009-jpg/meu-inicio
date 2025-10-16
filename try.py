# calculadora com while
while True:
    numero = input('digite um numero: ')
    numero_2 = input('digite um numero: ')
    operador = input('digite um operador[+-/*]: ')
    operação = f'{numero} {operador} {numero_2}'

    numeros_validos = None

    try:
        num_float = float(numero)
        num_float_2 = float(numero_2)
        numeros_validos = True    
    except:
        numeros_validos = None

    if numeros_validos is None:
        print('algum dos numeros estão errados ou os dois')
        continue

    op_perm = '+-/*'

    if operador not in op_perm:
        print('operador errado')
        continue

    if len(operador) < 1:
        print('digite só um operador')
        continue

    continuação = input(f'confirma essa operação?: {operação} /' 
                        'responda somente com [s]im ou [n]ão: ').lower().startswith('s')

    if continuação == 's':
        continue
    else:
        sair = True

    if operador == '+':
        print(f"{num_float + num_float_2} é seu resultado!")

    elif operador == '-':
        print(f"{num_float - num_float_2} é seu resultado!")

    elif operador == '*':
        print(f"{num_float * num_float_2} é seu resultado!")

    elif operador == '/':
        print(f"{num_float / num_float_2} é seu resultado!")

    else:
        print("entrou nas backroom's?")

    sair = input('Quer sair? [s] ou [n]: ').lower().startswith('s')
    if sair is True:
        break
