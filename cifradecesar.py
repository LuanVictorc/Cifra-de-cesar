alfabeto = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
            'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def localizador(pesq):
    contador = 0
    for i in alfabeto:
        if pesq in i:
            return contador
        else:
            contador += 1
def localizador_crip(pesq, alfabeto_crip:list):
    contador = 0
    for i in alfabeto_crip:
        if pesq in i:
            return contador
        else:
            contador += 1
def criptografar():
    alfabeto_crip = alfabeto[:]
    frase = input('Digite a frase: ')
    n = int(input('Quantidade deslocada:\nOBS: Escolha no máximo 25\n '))
    for i in range(1, n + 1):
        alfabeto_crip.append(alfabeto_crip[0])
        alfabeto_crip.pop(0)
    frasecrip = ''
    for i in frase:
        indice = localizador(i)
        frasecrip += alfabeto_crip[indice]
    print(f'Sua frase criptografada é: {frasecrip}')
    print(alfabeto_crip)
    main()
def descriptografar():
    alfabeto_crip = alfabeto[:]
    frase = input('Digite a frase: ')
    n = int(input('Quantidade deslocada:\nOBS: Escolha no máximo 25\n'))
    if n <= 25:
        for i in range(1, n + 1):
            alfabeto_crip.append(alfabeto_crip[0])
            alfabeto_crip.pop(0)
        frasecrip = ''
        for i in frase:
            indice = localizador_crip(i, alfabeto_crip)
            frasecrip += alfabeto_crip[indice - n]
        print(f'Sua frase descriptografada é: {frasecrip}')
        print(alfabeto_crip)
        main()
    else:
        print('Escolha abaixo de 25')
        main()
def main():
    q1 = int(input('1 - Criptografar\n2 - Descriptografar\n'))
    if q1 == 1:
        criptografar()
    if q1 == 2:
        descriptografar()
main()
