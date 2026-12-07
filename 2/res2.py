#PROBLEMA 2-1: waypoints é uma lista circular (depois de v tenho r novamente). program diz qual o próximo waypoint. 
#para cada caractere em program, quero saber a distancia que é preciso percorrer nos waypoints para o próximo waypoint. 
#o resultado é a distancia total percorrida ao fim do programa.


#input
program = 'gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo'
# program = 'rybryb'
#lista fixa de waypoints
waypoints = ['r','o','y','g','b','v']

totalDistance = 0
currWaypointIndex = 0
for nextWaypoint in program: #itera sobre os caracteres na strig (me lembra C)
    if(nextWaypoint == waypoints[currWaypointIndex]): 
        #isso aqui foi o pulo do gato, se mudo pra r com próximo waypoint r, preciso fazer
        #um loop completo na lista de waypoints até o PRÓXIMO r, senão só iria pular para o próximo.
        totalDistance += 6
    else:
        while(nextWaypoint != waypoints[currWaypointIndex]):
            currWaypointIndex += 1
            if(currWaypointIndex > 5): #implementação bem tosca da array circular
                currWaypointIndex = 0
            totalDistance += 1
print(totalDistance)

#PROBLEMA 2-2: dado um programa, rearranjar os waypoints para garantir a maior distância possível
#ideia: a maior distância vai ser apenas a array de waypoints em ordem revesa a partir do waypoint atual.

maxDistance = 0
currWaypointIndex = 0
for nextWaypoint in program: 
    if(nextWaypoint == waypoints[currWaypointIndex]): 
        totalDistance += 6
    else:
        longestNextSteps = waypoints[waypoints.index(nextWaypoint)::-1] #array reversa a partir do index atual
        #remove o primeiro item da string para não contar no próximo passo
        program = program[1:]         #program = programa a partir do index 1
        for step in longestNextSteps:
            if(step in program):
                maxDistance += 6 - longestNextSteps.index(step)
print(maxDistance)