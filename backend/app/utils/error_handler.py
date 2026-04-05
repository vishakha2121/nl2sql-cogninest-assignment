from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from typing import Dict, Any

async def generic_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Generic error handler for all exceptions"""
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": str(exc),
            "message": "An internal server error occurred"
        }
    )

async def http_error_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
            "message": exc.detail
        }
    )

def register_error_handlers(app):
    """Register all error handlers with the app"""
    app.add_exception_handler(Exception, generic_error_handler)
    app.add_exception_handler(HTTPException, http_error_handler)