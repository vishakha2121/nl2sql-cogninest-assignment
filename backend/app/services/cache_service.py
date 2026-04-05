from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import json

from app.config import config

class CacheService:
    def __init__(self):
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.ttl = config.CACHE_TTL
    
    def get(self, key: str) -> Optional[Dict[str, Any]]:
        """Get cached value"""
        if key in self.cache:
            entry = self.cache[key]
            if datetime.now() < entry["expires_at"]:
                return entry["value"]
            else:
                del self.cache[key]
        return None
    
    def set(self, key: str, value: Dict[str, Any]) -> None:
        """Set cached value"""
        self.cache[key] = {
            "value": value,
            "expires_at": datetime.now() + timedelta(seconds=self.ttl)
        }
    
    def clear(self) -> None:
        """Clear all cache"""
        self.cache.clear()
    
    def delete(self, key: str) -> None:
        """Delete specific cache entry"""
        if key in self.cache:
            del self.cache[key]

cache_service = CacheService()