#PROBLEMA 2-1: waypoints é uma lista circular (depois de v tenho r novamente). program diz qual o próximo waypoint. 
#para cada caractere em program, quero saber a distancia que é preciso percorrer nos waypoints para o próximo waypoint. 
#o resultado é a distancia total percorrida ao fim do programa.


#input
program = 'gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo'
# program = 'rybryb'
#lista fixa de waypoints
waypoints = ['r','o','y','g','b','v']

# totalDistance = 0
# currWaypointIndex = 0
# for nextWaypoint in program: #itera sobre os caracteres na strig (me lembra C)
#     if(nextWaypoint == waypoints[currWaypointIndex]): 
#         #isso aqui foi o pulo do gato, se mudo pra r com próximo waypoint r, preciso fazer
#         #um loop completo na lista de waypoints até o PRÓXIMO r, senão só iria pular para o próximo.
#         totalDistance += 6
#     else:
#         while(nextWaypoint != waypoints[currWaypointIndex]):
#             currWaypointIndex += 1
#             if(currWaypointIndex > 5): #implementação bem tosca da array circular
#                 currWaypointIndex = 0
#             totalDistance += 1
# print(totalDistance)

#PROBLEMA 2-2: dado um programa, rearranjar os waypoints para garantir a maior distância possível
#ideia: a maior distância vai ser apenas a array de waypoints em ordem revesa a partir do waypoint atual.


CICLO = "roygbv"
PESO = {'r': 6, 'v': 5, 'b': 4, 'g': 3, 'y': 2, 'o': 1}

def distancia(program):
    total = 0
    atual = 0  
    for cor in program:
        alvo = CICLO.index(cor)
        passo = ((alvo - atual) % 6) or 6 # mesma cor = 6, não 0
        total += passo
        atual = alvo
    return total

# Parte 1
print(distancia(program))

# Parte 2
reordenado = ''.join(sorted(program, key=PESO.get, reverse=True))
print(distancia(reordenado))