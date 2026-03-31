class BSemiring:
    def __init__(self, n, i):
        if n <= 0:
            raise ValueError("n must be positive")
        if not (0 <= i < n):
            raise ValueError("i must satisfy 0 <= i < n")

        self.n = n
        self.i = i

    def add(self, x, y):
        s = x + y
        if s <= self.n - 1:
            return s
        return self.i + ((s - 1) % (self.n - self.i))

    def mult(self, x, y):
        p = x * y
        if p <= self.n - 1:
            return p
        return self.i + ((p - 1) % (self.n - self.i))

    def zero(self):
        return 0

    def one(self):
        return 1

    def cayley_add(self):
        w = len(str(self.n - 1))

        print(" + | ", end="")
        for k in range(self.n):
            print(f"{k:>{w}}", end=" ")
        print()

        print("-" * ((w + 1) * self.n + 4))

        for x in range(self.n):
            print(f"{x:>{w}} | ", end="")
            for y in range(self.n):
                print(f"{self.add(x, y):>{w}}", end=" ")
            print()

    def cayley_mult(self):
        w = len(str(self.n - 1))

        print(" * | ", end="")
        for k in range(self.n):
            print(f"{k:>{w}}", end=" ")
        print()

        print("-" * ((w + 1) * self.n + 4))

        for x in range(self.n):
            print(f"{x:>{w}} | ", end="")
            for y in range(self.n):
                print(f"{self.mult(x, y):>{w}}", end=" ")
            print()

    def __repr__(self):
        return f"BSemiring(n={self.n}, i={self.i})"