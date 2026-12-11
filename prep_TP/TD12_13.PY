# from pileObjet1 import *

from math import sqrt

# #TD 12 EXERCICE 1

# #QUESTION A:

# def calculer(a,b,operation:str) :
#      if operation == "+" :
#         return a+b
#      elif operation == "-" :
#         return a-b
#      elif operation == "/" :
#         return a/b
#      elif operation == "*":
#         return a*b
#      else :
#          return None

# #QUESTION B :

# def calculer2(p) :
#     op =  depiler(p)
#     x1 = depiler(p)
#     x2 = depiler(p)

#     return calculer(x1,x2,op)

# def prog() :
#     a=int(input("entrer a : "))
#     b=int(input("entre b : "))
#     o=input("quel est l'operation : ")
#     #print(calculer(a,b,operation))

#     accu=Pile(3)
#     empiler(accu,o)
#     empiler(accu,a)
#     empiler(accu,b)
#     print("resultat :", calculer2(3))

# # prog()

# # QUESTION c :

# def calculer3(p) :
#     op =  depiler(p)
#     x1 = depiler(p)
#     x2 = depiler(p)

#     return calculer(x1,x2,op)

# def prog() :
#     a=int(input("entrer a : "))
#     b=int(input("entre b : "))
#     o=input("quel est l'operation : ")
#     #print(calculer(a,b,operation))

#     accu=Pile(3)
#     empiler(accu,a)
#     empiler(accu,b)
#     empiler(accu,o)
#     print("resultat :", calculer2(3))

# # prog()

# # QUESTION D :

# def calculer3(p) :
#     x1 =  depiler(p)
#     x2 = depiler(p)
#     op = depiler(p)

#     return calculer(x1,x2,op)

# def calculExpression(p):
#     val = calculer3(p)
#     if estVide(p):
#         return val
#     else:
#         empiler(p,val)
#         return calculExpression(p)
    

# def prog() :
#     a=int(input("entrer a : "))
#     b=int(input("entre b : "))
#     o=input("quel est l'operation : ")
#     #print(calculer(a,b,operation))
#     # accu=Pile(3)
#     # empiler(accu,o)
#     # empiler(accu,a)
#     # empiler(accu,b)
#     # print("resultat :", calculer2(3))
    
#     expr=Pile(10)
#     empiler(expr,"-")
#     empiler(expr,4)
#     empiler(expr,"+")
#     empiler(expr,3)
#     empiler(expr,6)
#     print("6+3-4",calculExpression(expr))

# # prog()


# # QUESTION E :

# def calculer3(p) :
#     x1 =  depiler(p)
#     x2 = depiler(p)
#     op = depiler(p)

#     return calculer(x1,x2,op)

# def calculExpression(p):
#     val = calculer3(p)
#     if estVide(p):
#         return val
#     else:
#         empiler(p,val)
#         return calculExpression(p)
    

#def prog() :
    #a=int(input("entrer a : "))
    #b=int(input("entre b : "))
    #o=input("quel est l'operation : ")
    #print(calculer(a,b,operation))
    # accu=Pile(3)
    # empiler(accu,o)
    # empiler(accu,a)
    # empiler(accu,b)
    # print("resultat :", calculer2(3))
    
    # expr=Pile(10)
    # empiler(expr,"*")
    # empiler(expr,3)
    # empiler(expr,"-")
    # empiler(expr,2)
    # empiler(expr,5)
    # print("(5-2)*3 ",calculExpression(expr))

# prog()


# FICHE DE TD 13

# FICHE DE TD 13 :

# EXERCICE 1 :


class Point :
    def __init__(self,x=0,y=0) :
        self.abscicce= x
        self.ordonne= y
        
        
class Polygone:
    def __init__(self,n=3,s=[Point(0,0),Point(0,1),Point(1,0)]) :
        self.nb=n
        self.sommets=s
        
# QUESTION A :
      
def distance(a,b) :
    return sqrt((b.abscicce-a.abscicce)**2+(b.ordonne-a.ordonne)**2)

def prog() :
    Point1=Point(1,2)
    Point2=Point(1,4)
    print('la distance entre ces deux points est ',distance(Point1,Point2))
    
# prog()

# QUESTION B :

def perimetre_polygonne(p) :
    perimetre=0
    for i in range(1,p.nb) :
        perimetre=perimetre+distance(p.sommets[i-1],p.sommets[i])
        if(i==(p.nb)-1) :
            perimetre=perimetre+distance(p.sommets[0],p.sommets[p.nb-1])
    return perimetre

def prog() :
    triangle=Polygone()
    perimetre = perimetre_polygonne(triangle)
    print('le perimetre est : ' ,perimetre)
    
prog()



#Fiche de TD 13

#Exercice 2

class Polynome:
    def __init__(self, d=0, c=[0]):
        self.deg= d
        self.coef = c
        
#QUESTION A
        
def modifPolynome(pol,lst) :
    pol.deg = len(lst)-1
    pol.coef = lst

def afficherPolynome(pol) :
    for i in range (0,pol.deg):
        print(pol.coef[pol.deg-i],"*X^",pol.deg-i,end=" + ")
        
    print(pol.coef[0])
    
    
#QUESTION B :
#calcul de de f(x)
    
def calcul(pol,val) :
    res=0.0
    for i in range (0,pol.deg+1) :
        res = res + pol.coef[i]*pow(val,i)
    return res

#QUESTION C :
#calcul de la derivee

def calcul_derivee(pol):
    resultat = []
    for i in range (0,pol.deg) :
        resultat.append((i + 1) * pol.coef[i+1])
        
    return resultat











def prog():
    p = Polynome()
    modifPolynome(p,[1,2,-3,2])
    print([1,2,-3,2])
    print("Polynome = ",end=" ")
    afficherPolynome(p)
    print("p(3))=",calcul(p,3))
    print("la derivee est ",calcul_derivee(p))
    print("la derivee est donc ",calcul_derivee(p))
    
    
    
    
if __name__=="__main__":
    prog()


  
        