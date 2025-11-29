class FibonacciIterator:
    def __init__(self, max_elements):
        self.max_elements=max_elements
        
    def create_fibonnaci(self):
        a = 0
        b = 1
        lista = [0,1]
        for i in range(self.max_elements - 2):
            temp = b
            b += a
            a = temp
            lista.append(b)
        return lista
        
    def iterator(self):
        lista = self.create_fibonnaci()
        it = iter(lista)
        for i in range(self.max_elements):
            print(next(it))
