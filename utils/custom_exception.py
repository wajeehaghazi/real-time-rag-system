class DocumentNotFoundError(Exception):
    """Raised when a document is not found in the database."""
    
    def __init__(self, message="Document not found in the database."):
        self.message = message
        super().__init__(self.message)