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


class SuperQueue(Queue):
    def __init__(self):
        pass
    def ErrorHandling(self):
        def isEmpty():
            return self.__stck == list()



que = SuperQueue()
que.put(1)
que.put("dog")
que.put(False)

for i in range(4):
    if not que.ErrorHandling():
        print(que.get())
    else:
        print("Queue error")


