class Document:

    def read(self, role):
        if role == "admin":
            return "Confidential information"

        return "Access Denied"


document = Document()

print(document.read("admin"))


# This works perfectly for a simple requirement.

# However, suppose tomorrow you introduce:
# - Role-based access control.
# - Audit logging.
# - Rate limiting.
# - Caching.
# - Authentication

# If you implement everything inside Document, 
# the class becomes responsible for both document operations and 
# controlling access to those operations.