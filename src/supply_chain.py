from enum import Enum


class EdgeType(Enum):
    CONVEYER = 1
    ARM = 2


class VerticeType(Enum):
    SOURCE = 1
    MELTING = 2
    ASSEMBLY = 3
    CONTACT = 4


class Vertice:
    def __init__(self, vertice_type: VerticeType):
        self.neighbors = []
        self.type = vertice_type

    def add_vertice(
            self, 
            vertice: Vertice,
            edge_type: EdgeType
        ):
        assert(vertice.type != VerticeType.SOURCE)
        self.neighbors.append((edge_type, vertice))


class SupplyChainGraph:
    """
        Represents the graph associated to the supply chain:
        G = (V, E) is an oriented multigraph defined as:
        Multiple types of vertices:
        * Source (rate of output)
        * Melter (rate of output, item combustion time)
        * Assembly (rate of output and rate of input according
            to the crafting recipes)
        * Contact points -> used to link different type of edges together
        Multiple types of edges:
        * Conveyer belt (rate of items)
        * Arm (rate of items)
    """
    def __init__(self):
        self.vertices = []

    def generate_random(self, n_src):
        for _ in range(n_src):    
            self.vertices.append()