import time
from collections import deque
import threading
class LeakyBucket:
    def __init__(self, capacity, outflow_rate):
        self.capacity = capacity
        self.outflow_rate = outflow_rate
        self.queue = deque()
        self.size = 0
        self.lock = threading.Lock()
        t = threading.Thread(target= self.start)
        t.daemon = True
        t.start()

    def start(self):
        while True:
            time.sleep(1/self.outflow_rate*30)
            with self.lock:
                if self.queue:
                    rqt = self.queue.popleft()
                    self.size -= 1
                    print(f" {rqt} Request is processed")
    
    def rqt(self, rqt):
        with self.lock:
            if self.size < self.capacity:
                self.queue.append(rqt)
                self.size += 1 
                return True
            else:
                return False
    
t = LeakyBucket(3, 1)
#  1 rqt is processed in 30 secs
for i in range(10):
    if t.rqt(i):
        print(f"[{time.strftime('%X')}] Request {i} allowed")
    else:
        print(f"[{time.strftime('%X')}] Request {i} is rejected")
    time.sleep(10)












