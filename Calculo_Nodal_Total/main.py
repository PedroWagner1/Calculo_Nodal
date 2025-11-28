import calculos



def checar_tipo(valor, tipo):
    
    try:
         tipo(valor)    #   Tenta fazer o type conversion
    except ValueError:
        raise TypeError('O valor informado não corresponde ao tipo permitido')  #   Retorna erro caso não consiga.

def checar_valores(valor, lista_valores):

    if not valor in lista_valores:  #   Lança erro caso valor não esteja em lista_valores
        raise ValueError('O valor não está dentre os permitidos')   
    
    


while True:

    #   Velocidade de Transmissão do Enlace:
    print('Bem vindo. Digite a velocidade de transmissão do Enlace (Em Mbits):\n\n_> ', end='')

    vel_trans = input()
    checar_tipo(vel_trans, int)
    vel_trans = int(vel_trans)


    #   Unidade de medida para a distância total do enlace + distância total do enlace
    print('\nQual será a unidade de medida da distância total do enlace? [km / m]:\n\n_> ', end='')
    si = input()
    checar_valores(si.lower(), ['m', 'km'])

    print('\nAgora informe a distância total do Enlace:\n\n_> ', end='')
    dist_enlace = input()
    checar_tipo(dist_enlace, int)
    dist_enlace = int(dist_enlace)



    #   Tamanho em bits do Pacote:

    print('\nInforme o tamanho em bits do pacote:\n\n_> ')
    tam_pacote = input()
    checar_tipo(tam_pacote, int)
    tam_pacote = int(tam_pacote)



    #   Escolha do cenário hipotético de buffer de fila
    print('\nInforme o tipo de atraso de Fila escolhendo dentre os exemplos didáticos:\n(vazia, minima, lotacao, congestionamento)\n\n_> ', end='')
    atraso_fila = input()
    checar_valores(atraso_fila, ['vazia', 'minima', 'lotacao', 'congestionamento'])



    #   Calculo do atraso total:

    atraso_nodal_total = calculos.atraso_processamento() + calculos.atraso_fila(atraso_fila) + calculos.atraso_transmissao(tam_pacote, vel_trans) + calculos.atraso_propagacao(dist_enlace, si)


    #   Exibição:
    print(f'\n\nAtraso Nodal Total:\n\n{atraso_nodal_total:.6f} segundos\n')



    print('\n Deseja tentar novamente? [s/n]\n\n_> ', end='')
    escolha = input()
    checar_valores(escolha, ['s', 'n'])

    if escolha == 'n':
        break


