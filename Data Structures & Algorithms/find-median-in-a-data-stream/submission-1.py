class MedianFinder:
    # maxHeap for the left (smaller) half => use max number
    # minHeap for the right (larger) half => use min number

    def __init__(self):
        self.maxHeap = [] # add negative nums
        self.minHeap = []

    def addNum(self, num: int) -> None:
        # every num in minHeap > num in maxHeap
        if self.minHeap and num > self.minHeap[0]:
            heapq.heappush(self.minHeap, num)
        else:
            heapq.heappush(self.maxHeap, -num)
        
        # Rebalance: heap size diff should <= 1
        # if not: move element to another heap
        if len(self.minHeap) - len(self.maxHeap) > 1:
            val = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -val)
        if len(self.maxHeap) - len(self.minHeap) > 1:
            val = - heapq.heappop(self.maxHeap)
            heapq.heappush(self.minHeap, val)
        

    def findMedian(self) -> float:
        # odd: get one median
        if len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        # even: get two median = top element from maxHeap & minHeap 
        else:
            return (-self.maxHeap[0] + self.minHeap[0]) / 2


        
        