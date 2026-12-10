"""The Proxy design pattern is a structural design pattern that provides a
substitute or intermediary for another object to control access to it."""

from abc import ABC, abstractmethod


# Common interface
class Document(ABC):

    @abstractmethod
    def read(self):
        pass


# Real Subject
class RealDocument(Document):

    def read(self):
        return "Confidential company information"


# Proxy
class DocumentProxy(Document):

    def __init__(self, document, role):
        self.document = document
        self.role = role

    def read(self):
        if self.role == "admin":
            return self.document.read()

        return "Access Denied"


# Client code

document = RealDocument()

admin = DocumentProxy(document, "admin")
employee = DocumentProxy(document, "employee")

print(admin.read())
print(employee.read())