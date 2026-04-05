from vanna.core.user import UserResolver, User, RequestContext

class SimpleUserResolver(UserResolver):
    """Simple user resolver for Vanna Agent"""
    
    def resolve_user(self, request_context: RequestContext) -> User:
        return User(
            id="default_user",
            name="Default User",
            email="user@example.com"
        )