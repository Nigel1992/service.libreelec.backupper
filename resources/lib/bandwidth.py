import time


class UploadLimiter:
    def __init__(self, megabits_per_second=0, percent=100):
        percent = max(1, min(100, int(percent or 100)))
        self.rate = max(0.0, float(megabits_per_second or 0) * 125000.0 * percent / 100.0)
        self.started = time.monotonic()
        self.sent = 0

    def wait(self, amount):
        if not self.rate:
            return
        self.sent += amount
        delay = self.sent / self.rate - (time.monotonic() - self.started)
        if delay > 0:
            time.sleep(delay)


class ThrottledReader:
    def __init__(self, stream, limiter):
        self.stream, self.limiter = stream, limiter

    def read(self, size=-1):
        data = self.stream.read(size)
        if data:
            self.limiter.wait(len(data))
        return data
