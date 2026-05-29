class HistoryManager:
    """
    Хранение последних расчётов в памяти программы.
    """

    def __init__(self, limit=5):
        self.limit = limit
        self.history = []

    def add_record(self, record):
        self.history.insert(0, record)

        if len(self.history) > self.limit:
            self.history.pop()

    def get_history(self):
        return self.history