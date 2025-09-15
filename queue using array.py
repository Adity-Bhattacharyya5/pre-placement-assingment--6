class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, x):
        self.queue.append(x)

    def dequeue(self):
        if not self.queue:
            print("Queue Underflow")
            return None
        return self.queue.pop(0)

q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.dequeue())
print(q.dequeue())  

q.enqueue(40)
print(q.dequeue()) 
print(q.dequeue()) 
