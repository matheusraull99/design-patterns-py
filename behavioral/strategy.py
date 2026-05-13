from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data: list) -> list: ...

class BubbleSort(SortStrategy):
    def sort(self, data):
        d = data[:]; n = len(d)
        for i in range(n):
            for j in range(n-i-1):
                if d[j]>d[j+1]: d[j],d[j+1]=d[j+1],d[j]
        return d

class QuickSort(SortStrategy):
    def sort(self, data):
        if len(data)<=1: return data
        p=data[0]; l=[x for x in data[1:] if x<=p]; r=[x for x in data[1:] if x>p]
        return self.sort(l)+[p]+self.sort(r)

class Sorter:
    def __init__(self, strategy: SortStrategy): self._s = strategy
    def set_strategy(self, s: SortStrategy): self._s = s
    def sort(self, data): return self._s.sort(data)
