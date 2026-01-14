from fastapi import HTTPException, status


class NotFoundException(HTTPException):
    """Exception levée quand une ressource n'est pas trouvée."""
    
    def __init__(self, resource:  str, resource_id: int = None):
        detail = f"{resource} non trouvé(e)"
        if resource_id:
            detail = f"{resource} avec l'id {resource_id} non trouvé(e)"
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail
        )


class BadRequestException(HTTPException):
    """Exception levée pour une requête invalide."""
    
    def __init__(self, message: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )


class DatabaseException(HTTPException):
    """Exception levée pour une erreur de base de données."""
    
    def __init__(self, message: str = "Erreur de base de données"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=message
        )


class ValidationException(HTTPException):
    """Exception levée pour une erreur de validation."""
    
    def __init__(self, message:  str):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=message
        )