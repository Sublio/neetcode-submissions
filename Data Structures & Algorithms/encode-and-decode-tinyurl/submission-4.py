class Solution:
    def __init__(self):
        self.url = {}
    def encode(self, longUrl: str) -> str:
        short = str(len(self.url))
        self.url[short] = longUrl
        return short
    def decode(self, shortUrl: str) -> str:
        return self.url[shortUrl]