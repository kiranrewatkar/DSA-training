# class Tree:
#     def __init__(self,data):
#         self.data=data #("Drinks")("Hot")("Cold")
#         self.child=[]

#     def __str__(self,level=0):
#         ret="   "*level+str(self.data)+"\n"
#         for child in self.child:
#             ret+=child.__str__(level+1)
#         return ret

#     def addChild(self,object):
#         self.child.append(object)
#     print("Tree Node Added")


# rootNode=Tree("Drinks")
# Hot=Tree("Hot")
# Cold=Tree("Cold")
# Tea=Tree("Tea")
# Coffee=Tree("Coffee")
# NonAlcoholic=Tree("Non-Alcoholic")
# Alcoholic=Tree("Alcoholic")
# GreenTea=Tree("Green Tea")
# BlackTea=Tree("Black Tea")

# rootNode.addChild(Hot)
# rootNode.addChild(Cold)
# Hot.addChild(Tea)
# Hot.addChild(Coffee)
# Cold.addChild(NonAlcoholic)
# Cold.addChild(Alcoholic)
# Tea.addChild(GreenTea)
# Tea.addChild(BlackTea)

# print(rootNode)

'''-----------------------------------------------------------------------------'''

class Tree:
    def __init__(self, data):
        self.data = data
        self.child = []

    def __str__(self, level=0):
        ret = "   " * level + str(self.data) + "\n"

        for child in self.child:
            ret += child.__str__(level + 1)

        return ret

    def addChild(self, obj):
        self.child.append(obj)
        print("Tree Node Added")


# Creating Nodes
rootNode = Tree("N1")

N2 = Tree("N2")
N3 = Tree("N3")
N4 = Tree("N4")
N5 = Tree("N5")
N6 = Tree("N6")
N7 = Tree("N7")
N8 = Tree("N8")
N9 = Tree("N9")


# Building Tree
rootNode.addChild(N2)
rootNode.addChild(N3)

N2.addChild(N4)
N2.addChild(N5)

N3.addChild(N6)

N4.addChild(N7)
N4.addChild(N8)


# Printing Tree
print(rootNode)