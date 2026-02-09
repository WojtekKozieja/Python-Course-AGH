class FibonacciIterator:
    def __init__(self, max_elements):
        self.max_elements = max_elements
        self.a = 0
        self.b = 1
        self.iteracja = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.max_elements <= self.iteracja:
            raise StopIteration

        if self.iteracja == 0:
            self.iteracja += 1
            return 0
        elif self.iteracja == 1:
            self.iteracja += 1
            return 1
        self.iteracja += 1
        temp = self.b
        self.b += self.a
        self.a = temp
        return self.b
