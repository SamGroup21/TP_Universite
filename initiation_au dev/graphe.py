from graphviz import Digraph
import os


class Graphe :
    def __init__(self) :
        self.adj = dict()
        
    def ajoutSommet(self,s) :
        self.adj[s] = []
        
    def ajoutArc(self,s1,s2) :
        if s1 not in self.adj :
            self.adj[s1]= []
        if s2 not in self.adj :
            self.adj[s2] = []
        self.adj[s1].append(s2)
        self.adj[s2].append(s1)
        
    def voisins(self,s) :
        return self.adj[s]
    
    def __str__(self) :
        ch = str(self.adj)
        return ch
    
    def toImage(self):
        graphe = Digraph()
        for s in self.adj:
            graphe.node(s)
        for s in self.adj:
            for v in self.voisins(s):
                graphe.edge(s, v)
        graphe.render("graphe", view=True)




os.environ['PATH'] += os.pathsep + r"C:\Program Files\Graphviz\bin"

g = Digraph()
g.node("A")
g.node("B")
g.node("C")
g.edge("A", "B")
g.edge("B", "C", 'annotation')

g.render("exemple", view=True)



graph = Graphe()
graph.ajoutArc("A", "B")
graph.ajoutArc("A", "E")
graph.ajoutArc("B", "D")
graph.ajoutArc("B", "E")
graph.ajoutArc("E", "C")
print(graph)
print(graph.voisins("E"))
graph.toImage()
