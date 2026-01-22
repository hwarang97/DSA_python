class Heap:
    def __init__(self):
        self.heap = []

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _shift_down(self, idx):
        n = len(self.heap)
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = left + 1

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != idx:
                self._swap(idx, smallest)
                idx = smallest
            else:
                break

    def _shift_up(self, idx):
        curr = idx
        while curr > 0:
            parent = (curr - 1) // 2
            if self.heap[curr] < self.heap[parent]:
                self._swap(curr, parent)
                curr = parent

            else:
                break

    def push(self, x):
        self.heap.append(x)
        last_index = len(self.heap) - 1
        self._shift_up(last_index)

    def pop(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        pop_value = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self._shift_down(0)

        return pop_value

    def heapify(self, arr: list):
        self.heap = arr[:]
        n = len(self.heap)
        start_pos = (n - 1) // 2
        for i in range(start_pos, -1, -1):
            self._shift_down(i)


if __name__ == "__main__":
    arr = [1, 4, 2, 5, 3, 6]
    heap = Heap()
    for x in arr:
        heap.push(x)
        print(heap.heap)
