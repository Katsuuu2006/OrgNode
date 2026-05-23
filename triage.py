import heapq

class TaskTriageQueue:
    def __init__(self):
        self._queue = []
        self._index = 0

    def push(self, task_id, title, committee, urgency, deadline):
        # heapq is a min-heap by default. 
        # To make it a Max-Heap (highest urgency first), we store urgency as a negative number.
        # We include self._index to handle cases where two tasks have the exact same urgency.
        heapq.heappush(self._queue, (-urgency, self._index, {
            'id': task_id,
            'title': title,
            'committee': committee,
            'urgency': urgency,
            'deadline': deadline
        }))
        self._index += 1

    def pop(self):
        if self._queue:
            return heapq.heappop(self._queue)[2]
        return None

    def is_empty(self):
        return len(self._queue) == 0
