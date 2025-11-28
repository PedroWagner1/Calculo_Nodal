

def atraso_processamento():
    
    time = 1 * 10 ** -6     #  Valor fixo definido como atraso de processamento
    return time 



def atraso_fila(cenario):


    cenarios = ['vazia', 'minima', 'lotacao', 'congestionamento']

    #   Guard Clause: Finaliza função caso argumento não esteja em cenários.
    if not cenario in cenarios:
        raise ValueError('Não existe este cenário.')
    
    if cenario == 'vazia':
        return 0    #   0 segundos
    elif cenario == 'minima':
        return 0.0003   #   0.3ms
    elif cenario == 'lotacao':
        return 0.003    #   3ms
    elif cenario == 'congestionamento':
        return 0.01  #   10ms




def atraso_transmissao(L, R):
    
    atraso = L / (R * 10 ** 6)  #   Divide L por R e converte R em bits 
    return atraso


def atraso_propagacao(d, tipo):

    atraso_prop = 2 * 10 ** 8   #   Assumindo Fibra Óptica

    if tipo == 'm':
        atraso = d / atraso_prop
    else:
        atraso = (d * 10 ** 3) / atraso_prop    #   Converte km em metros aplicando a lógica
    
    return atraso

