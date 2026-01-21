import time

def czas(funkcja):
    def wrapper(*args, unit="seconds", **kwargs):
        start = time.time()
        wynik = funkcja(*args, **kwargs)
        end = time.time()
        czas = end - start
        if unit == "microseconds":
            czas *= 1000000
        print(f"czas wykonania: {czas} {unit}")
        return wynik
    return wrapper

@czas
def funkcja():
    time.sleep(3)


class Klasa():
    def __init__(self):
        pass
    @czas
    def metoda(self):
        print("przykldowa metoda")
        time.sleep(5)
    
        

