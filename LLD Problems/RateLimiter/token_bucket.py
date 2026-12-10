import threading
import time
class TokenBucket:
    def __init__(self, size, refill_rate):
        self.size = size
        self.tokens =[0,0]
        self.refill_rate = refill_rate
        self.lock = threading.Lock()
        t = threading.Thread(target=self.start)
        t.daemon = True
        t.start()


    def start(self):
        while True:
            time.sleep(60)
            for i in range(self.refill_rate):
                with self.lock:
                    if(len(self.tokens) < self.size):
                        self.tokens.append(0)
        
    def request(self):
        with self.lock:
            if self.tokens:
                print(f"request is accepted")
                self.tokens.pop()
                return True
            else:
                print(f"request is throttled")
                return False


tb = TokenBucket(2, 1)



for i in range(10):
    if tb.request():
        print(f"[{time.strftime('%X')}] Request {i} allowed")
    else:
        print(f"[{time.strftime('%X')}] Request {i} throttled")
    time.sleep(10)