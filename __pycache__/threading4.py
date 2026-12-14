import threading

class QueueV1:
    def __init__(self):
        self.queue = []
        self.lock = threading.Lock()

    def put(self, value):
        with self.lock:
            self.queue.append(value)
            print(f"{value} navbatga qo'shildi")

    def get(self):
        with self.lock:
            if not self.queue:
                print("Navbat bo'sh!")
                return

            value = self.queue.pop(0)
            print(f"{value} navbatdan olindi")

    def show(self):
        with self.lock:
            print("Navbat:", self.queue)


q = QueueV1()

t1 = threading.Thread(target=q.put, args=(10,))
t2 = threading.Thread(target=q.put, args=(20,))
t3 = threading.Thread(target=q.put, args=(30,))
t4 = threading.Thread(target=q.put, args=(40,))

t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()

q.show()

t5 = threading.Thread(target=q.get)
t6 = threading.Thread(target=q.get)
t7 = threading.Thread(target=q.get)

t5.start()
t6.start()
t7.start()

t5.join()
t6.join()
t7.join()

q.show()
