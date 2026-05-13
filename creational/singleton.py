class DatabaseConnection:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connected = True
            print("  [Singleton] Nova conexão criada")
        return cls._instance
    def query(self, sql): return f"Result of: {sql}"
