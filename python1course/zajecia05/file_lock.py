from pathlib import Path
from time import sleep

class FileLock():
    def __init__(self, filepath, timeout=10):
        self.filepath=filepath
        self.timeout=timeout
        self.my_lock=False #czy blokada jest nalozona przez ta instancje
        

    def __enter__(self):
        path_lock = Path(self.filepath+".lock")
        if( path_lock.exists()):
            sleep(self.timeout)
        if( path_lock.exists()):
            print(f"nie mozna uzyskac blokady pliku {self.filepath} - timeout")
            return
        
        self.my_lock=True
        path_lock.touch()
        print("otworzono plik")

    def __exit__(self, exc_type, exc_value, traceback):
        path_lock = Path(self.filepath+".lock")
        if exc_type:
            print(f"Wystapil wyjatek: {exc_value}")
        if self.my_lock:
            print("zamykanie pliku")
            path_lock.unlink()

        







#path.touch() tworzenie pliku
#path.unlink() usuwanie pliku