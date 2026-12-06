import time
import threading
def even(num):
    for i in range(2,num+1,2):
        print(i)
        time.sleep(1)

def odd(num):
    for i in range(1,num+1,2):
        print(i)
        time.sleep(1)

def floatnum():
    for i in range(1,50,2):
        print(float(i))
        time.sleep(1)

thread1=threading.Thread(target=even(50))
thread2=threading.Thread(target=odd(50))
thread3=threading.Thread(target=floatnum)

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print('All thread completed')