with open('3/input.txt',mode='r',encoding=None) as file:
    forest = file.read()
    matrix = forest.splitlines()
    forest = forest.replace('\n','')
    size = len(forest)
    side = int(size ** 0.5)
    windowSide = 2
    totalTrees = 0
    tiltedTrees = 0
    cornerIndexes = []
    while(windowSide <= side):
        for i in range(side):
            if(i + windowSide > side):
                break
            for j in range(side):
                if(j + windowSide > side):
                    break
                maxI = i + windowSide-1
                maxJ = j + windowSide-1
                # quadrado reto, 90deg
                if((matrix[i][j] == matrix[i][maxJ] == matrix[maxI][j] == matrix[maxI][maxJ] == '#') 
                    and ({(i,j),(i,maxJ),(maxI,j),(maxI,maxJ)} not in cornerIndexes)):
                        totalTrees += 1
                        cornerIndexes.append({(i,j),(i,maxJ),(maxI,j),(maxI,maxJ)})
                # rotacoes
                rotation = 1
                while((i + rotation <= side - 1) and (j + rotation <= side - 1) and (maxI-rotation > 0) and (maxJ-rotation > 0)):
                    if(matrix[i][j+rotation] == matrix[i+rotation][maxJ] == matrix[maxI-rotation][j] == matrix[maxI][maxJ-rotation] == '#'
                    and ({(i,j+rotation),(i+rotation,maxJ),(maxI-rotation,j),(maxI,maxJ-rotation)}) not in cornerIndexes):
                        tiltedTrees += 1
                        cornerIndexes.append({(i,j+rotation),(i+rotation,maxJ),(maxI-rotation,j),(maxI,maxJ-rotation)})
                    rotation += 1
                
        windowSide += 1
    print(f'Straight trees: {totalTrees}')
    print(f'All trees: {totalTrees + tiltedTrees}')