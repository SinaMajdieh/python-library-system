class BaseModel():
    @classmethod
    def from_row(cls, row):
        pass

    def pretty(self) -> str:
        """Human‑friendly CLI output"""
        return str(self.__dict__)

    def __str__(self):
        return self.pretty()
    
    def __repr__(self) -> str:
        return self.pretty()