"""
Cache Service Module
Simple in-memory cache for query results
"""

from typing import Dict, Any, Optional
from datetime import datetime, timedelta

class CacheService:
    """Simple in-memory cache service"""
    
    def __init__(self):
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.ttl = 3600  # 1 hour default
    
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

# Singleton instance
_cache_service = CacheService()

def get_cached_result(question: str) -> Optional[Dict[str, Any]]:
    """Get cached result for a question"""
    return _cache_service.get(question)

def set_cached_result(question: str, result: Dict[str, Any]) -> None:
    """Cache result for a question"""
    _cache_service.set(question, result)

def clear_cache() -> None:
    """Clear all cached results"""
    _cache_service.clear()