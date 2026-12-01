class Logger:
    def __init__(self):
        self.nextLimiter = {}  # maps message -> next allowed timestamp

    def hit(self, timestamp: int, message: str) -> bool:
        # Message arrives first time or after allowed time
        if message not in self.nextLimiter or timestamp >= self.nextLimiter.get(
            message, 0
        ):
            self.nextLimiter[message] = timestamp + 10
            return True
        return False


l = Logger()
print(l.hit(1, "abc"))
print(l.hit(2, "abcd"))
print(l.hit(3, "abce"))
print(l.hit(4, "abcf"))
print(l.hit(7, "abc"))
print(l.hit(11, "abc"))
print(l.hit(12, "abcf"))
