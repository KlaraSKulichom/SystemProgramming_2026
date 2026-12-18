class BrowserHistory:
    def __init__(self, homepage):
        self.history = [homepage]
        self.index = 0

    def visit(self, url):
        self.history = self.history[:self.index + 1]
        self.history.append(url)
        self.index += 1

    def back(self, steps):
        self.index = max(0, self.index - steps)
        return self.history[self.index]

    def forward(self, steps):
        self.index = min(len(self.history) - 1, self.index + steps)
        return self.history[self.index]

bh = BrowserHistory("home.com")
bh.visit("a.com")
bh.visit("b.com")
print(bh.back(1))
print(bh.forward(1))