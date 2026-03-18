class BoardState:
    def __init__(self, b1, b2):
       

    def __eq__(self, other):
        if isinstance(other, self.__class__):
           
        else:
            return False


    def __hash__(self):
        return hash((self.b1, self.b2))
 

    def __str__(self):
        return 