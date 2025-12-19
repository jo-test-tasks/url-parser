class AppError(Exception):
    """Base exception for all application errors"""

class DataLoadError(AppError):
    """Exception raised when data loading fails"""

class UrlExtractError(AppError):
    """Exception raised when URL extraction fails"""