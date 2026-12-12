# ============================================================
# SKIP ITERATOR
# ============================================================
# Key idea: LOOK AHEAD
#   The input is an iterator: you can only move forward with next(it), with no
#   indexing or len(). hasNext() must know whether a value that isn't skipped
#   exists, so we always keep the next answer ready in self.next_element.
#     hasNext() -> check whether next_element exists                   O(1)
#     next()    -> return next_element, then advance() to find the next one
#     advance() -> pull values, throwing away skipped ones, until one that isn't
#                  skipped is found (or the iterator runs out)
#
#   num == next_element -> it's the value our native next holds, so skip with advance
#   otherwise           -> record it in skip_dict (a count); advance() throws it away later
#
# Complexity:
#   hasNext() O(1); next(), skip() O(1) amortized; SC O(s) for pending skips
# ============================================================

class SkipIterator:
    def __init__(self, iterator):
        self.iterator = iterator
        self.skip_dict = {}             # value -> how many upcoming copies to skip
        self.next_element = None        # the next value to return (already found)
        self.advance()                   #IMPORTANT - even when you intiate a new list, 
        #we need next_element to be ready to go, so call it in the constructor too

    def advance(self):                  # find the next value that isn't skipped
        self.next_element = None
        while self.next_element == None:
            try:
                val = next(self.iterator)
            except StopIteration:
                break                   # the iterator is done: next_element stays None
            if val in self.skip_dict:   # waiting to be skipped: throw it away
                self.skip_dict[val] -= 1
                if self.skip_dict[val] == 0:
                    del self.skip_dict[val]
            else:
                self.next_element = val

    def hasNext(self):
        return self.next_element != None

    def next(self):
        if not self.hasNext():
            raise StopIteration()
        val = self.next_element
        self.advance()
        return val

    def skip(self, num):
        if self.next_element == num:    # our native next is pointing to current num and it needs to be skipped dont add to map just call advance
            self.advance()
        else:                           # it comes later: record it
            self.skip_dict[num] = self.skip_dict.get(num, 0) + 1


# Example usage:
nums = [2, 3, 5, 6, 5, 7, 5, -1, 5, 10]
it = SkipIterator(iter(nums))

print(it.hasNext())  # True
print(it.next())     # 2
it.skip(5)           # next_element is 3, so record {5: 1} for later
print(it.next())     # 3   (already found and waiting; the first 5 gets skipped by the advance after this)
print(it.next())     # 6
print(it.next())     # 5   (only ONE 5 was skipped, so this one comes through)
print(it.hasNext())  # True
print(it.next())     # 7
print(it.hasNext())  # True (-1, 5, 10 are still left)
