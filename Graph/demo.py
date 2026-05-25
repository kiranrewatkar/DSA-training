'''
Graph consist of finite sets of vertices and edges which connects a pair of nodes.
Nodes and Links

Graphs - 
Directed and Undirected
Weighted Unweighted

If a graph is complete or almost complete -> Adjacency Matrix
If number of edges are limited -> Adjacency Matrix

Python Dictionary Implementation:
{
A: []
B: []
C: []
}
'''
# class Graph:
#     def __init__(self):
#         self.adjacency_list = {}

#     def add_vertex(self, vertex):
#         if vertex not in self.adjacency_list:
#             self.adjacency_list[vertex] = []
#             return True
#         return False

#     def add_edge(self, vertex1, vertex2):
#         if vertex1 in self.adjacency_list and vertex2 in self.adjacency_list:
#             if vertex2 not in self.adjacency_list[vertex1]:
#                 self.adjacency_list[vertex1].append(vertex2)
#             if vertex1 not in self.adjacency_list[vertex2]:
#                 self.adjacency_list[vertex2].append(vertex1)
#             return True
#         return False

#     def remove_vertex(self, vertex):
#         if vertex in self.adjacency_list:
#             for other_vertex in list(self.adjacency_list[vertex]):
#                 self.adjacency_list[other_vertex].remove(vertex)
#             del self.adjacency_list[vertex]
#             return True
#         return False

#     def print_graph(self):
#         for vertex in self.adjacency_list:
#             print(vertex, ":", self.adjacency_list[vertex])


# my_graph = Graph()
# my_graph.add_vertex("A")
# my_graph.add_vertex("B")
# my_graph.add_vertex("C")
# my_graph.add_vertex("D")
# my_graph.add_vertex("E")
# my_graph.print_graph()

# my_graph.add_edge("A", "B")
# my_graph.add_edge("A", "C")
# my_graph.add_edge("A", "D")
# my_graph.add_edge("B", "E")
# my_graph.add_edge("C", "D")
# my_graph.add_edge("D", "E")
# my_graph.print_graph()

# my_graph.remove_vertex("E")
# my_graph.print_graph()

# my_graph.remove_vertex("D")
# my_graph.print_graph()

# my_graph.remove_vertex("A")
# my_graph.print_graph()

# my_graph.remove_vertex("B")
# my_graph.print_graph()

# my_graph.remove_vertex("Z")
# my_graph.print_graph()

'''======================================================================================================='''

'''WAP to print the number of lines , words and characters in a file'''
# import os.sys
# fname = input("Enter file name: ")
# if os.path.isfile(fname):
#     print("File exist", fname)
#     f = open(fname, "r")
# else:
#     print("File does not exist", fname)
#     sys.exit(0)
# lcount = wcount = ccount = 0
# for line in f:
#     lcount = lcount + 1
#     ccount = ccount + len(line)
#     words = line.split()
#     wcount = wcount + len(words)
# print("Number of lines: ", lcount)
# print("Number of words: ", wcount)
# print("The number of character: ", ccount)

'''======================================================================'''

class Graph:
    def __init__(self, vertices):
        self.V = vertices

        self.matrix = [[0 for _ in range(vertices)]
                       for _ in range(vertices)]
        
       # add edge
    def add_edge(self, u, v):
        self.matrix[u][v] = 1
        self.matrix[v][u] = 1
            
    def remove_edge(self, u, v):
        self.matrix[u][v] = 0
        self.matrix[v][u] = 0
        


    def display(self):
        for row in self.matrix:
            print(row)

g = Graph(4)
print()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1,3)
g.add_edge(2, 3)
    
g.display()


    
            
    
    

    