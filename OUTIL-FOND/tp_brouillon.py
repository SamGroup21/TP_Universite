#pivot
# exercice 2

def pivot(A, b, j):
    nb_ligne = len(A)
    ligne_max = j

    # Cherche l'indice de ligne (>= j) ayant la plus grande valeur absolue en colonne j
    for i in range(j + 1, nb_ligne):
        if abs(A[i][j]) > abs(A[ligne_max][j]):
            ligne_max = i

    # Échange les lignes dans A et les valeurs correspondantes dans b si nécessaire
    if ligne_max != j:
        A[j], A[ligne_max] = A[ligne_max], A[j]
        b[j], b[ligne_max] = b[ligne_max], b[j]
        

# exercice3     
        
def elimination_down(A, b, j):
    nb_ligne = len(A)
    nb_colonne = len(A[0])
    pivot_val = A[j][j]

    for i in range(j + 1, nb_ligne):
        facteur = A[i][j] / pivot_val

        # Annule la colonne j et met à jour le reste de la ligne i
        A[i][j] = 0
        for k in range(j + 1, nb_colonne):
            A[i][k] = A[i][k] - facteur * A[j][k]

        # Applique la même opération au second membre b
        b[i] = b[i] - facteur * b[j]
        
        
        
# exercice 4

def descente(A, b):
    nb_ligne = len(A)
    for j in range(nb_ligne - 1):
        pivot(A, b, j)
        elimination_down(A, b, j)
        
# exercice 5

def elimination_up(A, b, j):
    nb_colonne = len(A[0])
    pivot_val = A[j][j]

    for i in range(j):  # lignes de 0 à j - 1 (au-dessus de la ligne j)
        facteur = A[i][j] / pivot_val

        # Annule le coefficient au-dessus du pivot et met à jour le reste de la ligne i
        A[i][j] = 0
        for k in range(j + 1, nb_colonne):
            A[i][k] = A[i][k] - facteur * A[j][k]

        # Applique la même combinaison linéaire au second membre b
        b[i] = b[i] - facteur * b[j]
        

        








# TP2 : R1.07 :PIVOT DE GAUSS

# exercice 1 :

def affichage(A) :
    nb_ligne=len(A)
    nb_colonne=len(A[0])
    
    for i in range(nb_ligne):
        for j in range(nb_colonne) :
            print(A[i][j],end=" ")
        print()
        
affichage([[2,6,4],[1,3,4],[4,4,8]])

