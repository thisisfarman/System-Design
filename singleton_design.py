import threading
from typing import Self

class ThreadSafeSingleTon:
    _isinstance=None
    _lock=threading.Lock()
    def __new__(cls):
        with cls._lock:
            if cls._isinstance is None:
                cls._isinstance=super().__new__(cls)
            
            return cls._isinstance
    @staticmethod
    def get_instance():
        return ThreadSafeSingleTon()
    
def main():
    s1=ThreadSafeSingleTon.get_instance()
    s2=ThreadSafeSingleTon.get_instance()
    if s1 is s2:
        print('singleton is working')
        
if __name__=='__main__':
    main()
