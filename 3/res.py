with open('3/input.txt',mode='r',encoding=None) as file:
    forest = file.read()
    matrix = forest.splitlines()
    forest = forest.replace('\n','')
    size = len(forest)
    side = int(size ** 0.5)
    windowSide = 2
    totalTrees = 0
    while(windowSide <= side):
        for i in range(side):
            if(i + windowSide > side):
                break
            for j in range(side):
                if(j + windowSide > side):
                    break
                maxI = i + windowSide-1
                maxJ = j + windowSide-1
                if(matrix[i][j] == matrix[i][maxJ] == matrix[maxI][j] == matrix[maxI][maxJ] == '#'):
                    totalTrees += 1
                
        windowSide += 1
    print(totalTrees)