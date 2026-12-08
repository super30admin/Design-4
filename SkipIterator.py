
from collections import defaultdict

class SkipIterator:

    def __init__(self, it):
        # Store the original iterator and skip counts.
        self.it = iter(it)
        self.skip_map = defaultdict(int)

        # Buffer stores the next available element.
        self.next_val = None
        self.ready = False
        self.finished = False

    def _fill(self):
        # Find the next element that should not be skipped.
        while not self.ready and not self.finished:
            try:
                val = next(self.it)
            except StopIteration:
                self.finished = True
                return

            if self.skip_map[val] > 0:
                # Skip the element and decrease its pending count.
                self.skip_map[val] -= 1
            else:
                # Store the valid element without consuming it.
                self.next_val = val
                self.ready = True

    def hasNext(self):
        # Check if an element exists without consuming the buffer.
        self._fill()
        return self.ready

    def next(self):
        # Return the buffered element and clear the buffer.
        if not self.hasNext():
            raise StopIteration("No more elements")

        val = self.next_val
        self.ready = False
        return val

    def skip(self, val):
        # If the buffered element matches, skip it immediately.
        if self.hasNext() and self.next_val == val:
            self.ready = False
        else:
            # Otherwise, record a pending skip in the dictionary.
            self.skip_map[val] += 1


# Time Complexity:
# skip(): O(1) average.
# next() and hasNext(): O(1) amortized.
# Each original element is visited at most once, so total processing is O(n).
#
# Space Complexity:
# O(m) for the dictionary, where m is the number of distinct values
# with pending skip counts.
# O(1) additional space for the buffer and iterator state.
