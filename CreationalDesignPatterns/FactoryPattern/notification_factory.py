from abc import ABC, abstractmethod

# Product Interface
class Notification(ABC):
    @abstractmethod
    def send(self):
        pass 

# Concrete Products
class SMS(Notification):
    def send(self, message):
        print(f"The message is {message} and send through SMS")

# Concrete Products
class Email(Notification):
    def send(self, message):
        print(f"The message is {message} and send through Email")


class NotificationFactory:
    types = {
                    'sms': SMS,
                    'email': Email
                }
    @classmethod
    def create(cls, type):
        
        result = cls.types.get(type.lower())
        return result()

notification = NotificationFactory.create("email")
notification.send("Your order has been shipped!")

notification = NotificationFactory.create("sms")
notification.send("Your OTP is 123456")


