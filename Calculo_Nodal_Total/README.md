#   Script que Calcula Atraso Nodal Total entre dois Pontos.

Este script foi uma iniciativa pessoal minha devido ao meu interesse na área de redes, e ao fato de eu estar
atualmente lendo o livro Redes de Computadores - James F. Kurose, Keith W. Ross

Eu poderia ter aplicado POO na solução, mas devido a ser algo simples, optei por omitir esta prática.


Existem 4 tipos de atrasos nodais entre dois pontos:

<ul>
<li>Atraso de Processamento Nodal </li>
<li>Atraso de Fila (Buffer) </li>
<li>Atraso de Transmissão </li>
<li>Atraso de Propagação </li>
</ul>



#   Atraso de Processamento

<p>
    O atraso de processamento nodal em redes de comutadores de pacotes (redes digitais), diz respeito ao tempo
    em que um comutador leva para analisar um pacote (seu cabeçalho), definir seu enlace de saída e realizar a
    correção de erros. O atraso de processamento é algo difícil de definir e não existe fórmula exata para tal, portanto este tempo será omitido (ou definido como um valor fixo em microsegundos) na solução.

</p>


#   Atraso de Fila (Buffer de Saída)

<p>

    O atraso de fila (ou buffer de fila) é o tempo em que um pacote fica aguardando para
    ser transmitido no enlace. Caso não haja pacotes em sua frente para ainda serem transmitidos, então o
    tempo do atraso será zero. Quanto mais pacotes estiverem a sua frente aguardando a tranmissão, maior será
    o tempo do atraso de fila.

    O atraso de fila depende de fatores como congestionamento da rede e natureza do tráfego, logo não possui
    uma fórmula específica. Por este motivo, a função será omitida (ou informada pelo usuário o tempo)


    Obs: Foi-se criado alguns cenários hipotéticos assumindo valores fixos para o atraso de fila, nos quais podem ser escolhidos pelo usuário

</p>



#   Atraso de Transmissão

<p>

    O atraso de transmissão de um pacote é o tempo no qual um concentrador leva para enviá-lo ao meio físico.

    A fórmula utilizada para se calcular o atraso de transmissão é:

    <code>
    atraso = L / R

    # L = Tamanho em bits do pacote
    # R = Velocidade de transmissão do enlace
    </code>

    Este é o tempo exigido para empurrar os bits de um pacote para o enlace.

</p>


#   Atraso de Propagação

<p>

    O atraso de propagação diz respeito a quanto tempo um pacote demora para chegar ao destino final em um enlace através do meio físico.

    A velocidade de propagação do enlace depende do meio físico (Fibra óptica, par de fios de cobre, etc)

    A velocidade de propagação está na faixa de:

    2 * 10^8 m/s a 3 * 10^8 m/s

    O atraso de propagação é:

    Distância entre dois roteadores dividida pela velocidade de propagação. (d/s)





<p>



#   Simplificação do ciclo de atrasos de um pacote

Pacote chega em comutador -> É processado -> Aguarda na fila (caso haja pacotes a sua frente) -> É transmitido -> É propagado no meio físico -> Chega no destino -> É processado -> (...)

Este ciclo se repete até um pacote alcançar seu destino final.


