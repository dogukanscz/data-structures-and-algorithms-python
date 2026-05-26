class BinHeap:
    def __init__(self):
        self.heapList = [0]   # 0. index kullanılmayacak
        self.currentSize = 0  # kaç eleman var

    def percUp(self, i):
        while i // 2 > 0:  # parent varsa
            if self.heapList[i] < self.heapList[i // 2]:  # parent'tan küçükse
                tmp = self.heapList[i // 2]
                self.heapList[i // 2] = self.heapList[i]
                self.heapList[i] = tmp
            i = i // 2  # bir üst parent'a çık

    def insert(self, k):
        self.heapList.append(k)           # sona ekle
        self.currentSize += 1             # eleman sayısını artır
        self.percUp(self.currentSize)     # yukarı süzdür

    def findMin(self):
        """En küçük elemanı (kök) döndürür, heap boşsa None döner."""
        if self.currentSize == 0:
            return None
        return self.heapList[1]

    def percDown(self, i):
        while (i * 2) <= self.currentSize:      # sol çocuk varsa
            mc = self.minChild(i)               # küçük çocuk index'i
            if self.heapList[i] > self.heapList[mc]:  # parent > child
                tmp = self.heapList[i]
                self.heapList[i] = self.heapList[mc]
                self.heapList[mc] = tmp
            i = mc                               # aşağı in

    def minChild(self, i):
        if i * 2 + 1 > self.currentSize:        # sağ çocuk yoksa
            return i * 2                        # sadece sol çocuk
        else:
            if self.heapList[i*2] < self.heapList[i*2+1]:
                return i * 2                    # sol daha küçük
            else:
                return i * 2 + 1                # sağ daha küçük

    def delMin(self):
        retval = self.heapList[1]                      # min
        self.heapList[1] = self.heapList[self.currentSize]  # son elem köke
        self.currentSize -= 1
        self.heapList.pop()                            # sonu sil
        self.percDown(1)                               # kökten aşağı düzelt
        return retval