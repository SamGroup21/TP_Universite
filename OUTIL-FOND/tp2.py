def affichage(A):
    nb_ligne=len(A)
    nb_colonne=len(A[0])
    
    for i in range(nb_ligne) :
        for j in range(nb_colonne) :
           print(A[i][j],end=" ")
        print()
           
affichage([[2,6,4],[1,3,4],[4,4,8]])

def pivot(A,b,j) :
    nb_ligne = len(A)
    ligne_max = j
    
    for i in range(j+1,nb_ligne) :
        if abs(A[i][j]> abs(A[ligne_max][j])) :
            ligne_max = i
            
    if ligne_max != j:
        A[j],A[ligne_max] = A[ligne_max], A[j]
        b[j], b[ligne_max] = b[ligne_max], b[j]
A=[[2,6,4],[1,3,4],[4,4,8]]
b=[10,3,4]    
pivot(A,b,0)  
print(A) 
        