class  Fruct:
    MIN_WEIGHT = 100
    
    def __init__(self, color, weight, size):
        self._color = color
        self.weight = weight
        self.size = size
        
    @property
    def color(self):
        return self._color
    
    @color.setter
    def color(self, color):
        self._color = color
   
#    вызывается когда атребут не найден
    def __getattr__(self, name): 
        return 'No such attribute'
    
    def __setattr__(self, name, value):
        
        
l = Fruct('red', 100, 10)
m = Fruct('gren', 101, 10)

l.color='blue'
print(l.colors)
