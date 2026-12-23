import random

FRACTIONS = [0.1, 0.2, 0.3, 0.4, 0.5]

class IntervalQAgent:
    def __init__(self, min_val=1, max_val=100):
        self.min_val, self.max_val = min_val, max_val
        self.q, self.count = {}, {}

    def _pick(self, low, high, epsilon):
        n = high - low + 1
        if random.random() < epsilon:
            f = random.choice(FRACTIONS)
        else:
            f = min(FRACTIONS, key=lambda f: self.q.get((n, f), 0))
        return (n, f), low + round(f * (n - 1))

    def choose(self, low, high):
        return self._pick(low, high, 0)[1]

    def train(self, episodes=3000):
        for e in range(1, episodes + 1):
            target = random.randint(self.min_val, self.max_val)
            low, high, path = self.min_val, self.max_val, []
            while True:
                key, guess = self._pick(low, high, max(0.05, 1 - e / (episodes * 0.8)))
                path.append(key)
                if guess == target:
                    break
                low, high = (guess + 1, high) if guess < target else (low, guess - 1)
            for i, key in enumerate(path):
                self.count[key] = self.count.get(key, 0) + 1
                old = self.q.get(key, 0)
                self.q[key] = old + (len(path) - i - old) / self.count[key]