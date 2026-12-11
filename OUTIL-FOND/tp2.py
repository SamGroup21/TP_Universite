# TP2 : PIVOT DE GAUSS


# exercice 1

def affichage(A):
    nb_ligne=len(A)
    nb_colonne=len(A[0])
    
    for i in range(nb_ligne) :
        for j in range(nb_colonne) :
           print(A[i][j],end=" ")
        print()
           
affichage([[2,6,4],[1,3,4],[4,4,8]])

# exercice 3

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
        
        
def elimination_down(A,b,j) :
    n = len(A)
    #nb_colonne = len(A[0])
    pivot_val =A[j][j]
    
    for i in range(j+1,n):
        facteur= A[i][j]/pivot_val
        
        A[i][j] = 0
        for k in range(j+1,n):
            A[i][k] = A[i][k] - facteur*A[j][k]
            
        b[i] = b[i]-facteur*b[j]
    

#A=[[2,6,4],[1,3,4],[4,4,8]]
#b=[10,3,4]    
#elimination_down(A,b,0)  
#print(A)


#exercice 4
            
def descente(A,b) :
    n=len(A)
    for j in range(n-1) :
        pivot(A,b,j)
        elimination_down(A,b,j)
        

A=[[2,6,4],[1,3,4],[4,4,8]]
b=[10,3,4]    
descente(A,b)  
print(A)

#exercice 5

def elimination_up(A,b,j) :
    n=len(A)
    pivot_val=A[j][j]
    
    for i in range(j):
        facteur=A[i][j]/pivot_val
        
        for k in range(j,n):
            A[i][k] = A[i][k]- facteur*A[j][k]
            
        b[i] = b[i]-facteur*b[j]
        
#exercice 6
        
def remontee(A,b) :
    n=len(A)
    descente(A,b)
    for j in range(n-1):
        elimination_up(A,b,j)
        
A=[[2,6,4],[1,3,4],[4,4,8]]
b=[10,3,4]    
remontee(A,b)
print(A)
print(b)
    
    
#exercice 7

def resoudre_diagonal(A,b) :
    n=len(A)
    x=[]
    for i in range(n):
        x.append(b[i]/A[i][i])
        return x
   
A=[[2,6,4],[1,3,4],[4,4,8]]
b=[10,3,4] 
resoudre_diagonal(A,b)