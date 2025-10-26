class abc:
    def __init__(self, value):
        self.value = value

    def reverse(self):
        return self.value[::-1]
    

ex = abc("example")
print(ex.reverse())  

