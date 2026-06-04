class QueueError(Exception):
    pass


class Queue:
    def __init__(self):
        self.__stck = list()


    def put(self, elem):
        self.__stck.insert(0, elem)

    def get(self):
        if len(self.__stck) == 0:
            raise QueueError("Queue is empty")
        return self.__stck.pop(0)


que = Queue()
que.put(1)
que.put("dog")
que.put(False)
try:
    for i in range(4):
        print(que.get())
except:
    print("Queue error")
