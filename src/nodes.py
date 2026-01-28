from abc import ABC
from typing import List, Optional




#Nodes:

class Node(ABC):

    """
    Base class representing a generic node in a hierarchical structure.

    This class serves as a parent for different types of nodes such as folders, files,
    sequences of nodes, and repeated nodes.
    """

    pass

class CreateFolder(Node):

    """
    Represents a folder node that can contain child nodes.

    Attributes:
        name (str): The name of the folder.
        children (list[Node]): A list of child nodes contained in this folder.
    """

    name: str
    children: List[Node]

    def __init__(self, name: str, children: Optional[List[Node]] = None) -> None:

        """
        Initializes a CreateFolder node with a name and optional child nodes.

        Args:
            name (str): The name of the folder.
            children (list[Node], optional): A list of child nodes. Defaults to an empty list.
        """

        self.name = name
        self.children = children or []

class CreateFile(Node):

    """
    Represents a file node.

    Attributes:
        name (str): The name of the file.
    """
    
    name: str

    def __init__(self, name: str):

        """
        Initializes a CreateFile node with a name.

        Args:
            name (str): The name of the file.
        """

        self.name = name

class Sequence(Node):

    """
    Represents a sequence of nodes that should be executed in order.

    Attributes:
        nodes (list[Node]): A list of nodes that make up the sequence.
    """
    
    nodes: List[Node]

    def __init__(self, nodes: List[Node]):

        """
        Initializes a Sequence node with a list of nodes.

        Args:
            nodes (list[Node]): The nodes that belong to the sequence.
        """

        self.nodes = nodes

class Repeat(Node):

    """
    Represents a node that repeats a sequence of nodes a specified number of times.

    Attributes:
        times (int): The number of times to repeat the nodes.
        nodes (list[Node]): The list of nodes to be repeated.
    """

    times: int
    nodes: List[Node]

    def __init__(self, times: int, nodes: List[Node]):

        """
        Initializes a Repeat node with a repetition count and nodes.

        Args:
            times (int): The number of repetitions.
            nodes (list[Node]): The nodes to repeat.
        """

        self.times = times
        self.nodes = nodes
























#Ejemplo del plan:

#FFSG.exe  PathExample  "F=Proyecto>(F=src>(f=main.py+f=utils.py)+F=docs>(f=README.md+f=desing.txt)+F=test>(f=test_main.py))"​

CreateFolder("Proyecto", children=[
    Sequence([
        CreateFolder("src", children=[
            Sequence([
                CreateFile("main.py"), 
                CreateFile("utils.py")
            ])
        ]), 
        CreateFolder("docs", children=[
            Sequence([
                CreateFile("README.md"), 
                CreateFile("desing.txt")
            ])
        ]), 
        CreateFolder("test", children=[
            CreateFile("test_main.py")
        ])
    ])
])