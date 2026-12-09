class MaxHeap:
    def __init__(self):
        self.heap=[]
    def insert(self,value):
        self.heap.append(value)
        i=len(self.heap)-1
        while i>0:
            parent=(i-1)//2
            if self.heap[i]>self.heap[parent]:
                self.heap[i],self.heap[parent]=self.heap[parent],self.heap[i]
                i=parent
            else:
                break
    def get_max(self):
        if not self.heap:
            return
        return self.heap[0]
    def remove_max(self):
        if not self.heap:
            return
        minimum=self.heap[0]
        self.heap[0]=self.heap[-1]
        self.heap.pop()
        i=0
        while 2*i+1<len(self.heap):
            left=2*i+1
            right=2*i+2
            highest=left
            if right<len(self.heap) and self.heap[right]>self.heap[highest]:
                highest=right
            if self.heap[i]>=self.heap[highest]:
                break
            self.heap[i],self.heap[highest]=self.heap[highest],self.heap[i]
            i=highest
        return minimum

heap=MaxHeap()
arr = [7, 2, 9, 1, 5]
for ele in arr:
    heap.insert(ele)
print(heap.heap)
print(heap.get_max())
print(f"removed ele {heap.remove_max()}\n {heap.heap}")