class HttpBadRequest(Exception):
    def __init__(self, message: str = "Bad Request") -> None:
        super().__init__(message)
        self.status_code = 400
        self.name = "HttpBadRequest"
        self.message = message
