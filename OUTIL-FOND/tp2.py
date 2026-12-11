def affichage(A):
    nb_ligne=len(A)
    nb_colonne=len(A[0])
    
    for i in range(nb_ligne) :
        for j in range(nb_colonne) :
           print(A[i][j],end=" ")
        print()
           
affichage([[2,6,4],[1,3,4],[4,4,8]])
        