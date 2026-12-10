from abc import ABC, abstractmethod

# ===== Request Object =====
class Request:
    def __init__(self, user=None, role=None, data=None):
        self.user = user
        self.role = role
        self.data = data


# ===== Abstract Handler =====
class Handler(ABC):
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler  # Enables chaining

    @abstractmethod
    def handle(self, request):
        pass


# ===== Concrete Handlers =====

class Authenticator(Handler):
    def handle(self, request):
        if not request.user:
            print("❌ Authentication failed: No user")
            return
        print(f"✅ Authenticated user: {request.user}")
        if self.next_handler:
            self.next_handler.handle(request)


class Authorizer(Handler):
    def handle(self, request):
        if request.role != "admin":
            print("❌ Authorization failed: User not admin")
            return
        print(f"✅ Authorized role: {request.role}")
        if self.next_handler:
            self.next_handler.handle(request)


class DataValidator(Handler):
    def handle(self, request):
        if not request.data or "name" not in request.data:
            print("❌ Validation failed: 'name' is required")
            return
        print(f"✅ Validated data: {request.data}")
        if self.next_handler:
            self.next_handler.handle(request)


# ===== Set Up Chain =====
auth = Authenticator()
authz = Authorizer()
validator = DataValidator()

auth.set_next(authz).set_next(validator)


# ===== Test Requests =====

print("\n--- Request 1: Valid ---")
req1 = Request(user="alice", role="admin", data={"name": "Alice"})
auth.handle(req1)

print("\n--- Request 2: Missing User ---")
req2 = Request(user=None, role="admin", data={"name": "Bob"})
auth.handle(req2)

print("\n--- Request 3: Unauthorized Role ---")
req3 = Request(user="bob", role="guest", data={"name": "Bob"})
auth.handle(req3)

print("\n--- Request 4: Invalid Data ---")
req4 = Request(user="charlie", role="admin", data={})
auth.handle(req4)
