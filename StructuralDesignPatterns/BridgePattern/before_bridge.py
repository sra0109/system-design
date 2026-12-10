from abc import ABC, abstractmethod


class Notification(ABC):

    @abstractmethod
    def notify(self, recipient, data):
        pass


class TransactionEmailNotification(Notification):

    def notify(self, recipient, data):
        message = f"Transaction of Rs.{data['amount']} successful"
        print(f"Email to {recipient}: {message}")


class TransactionSMSNotification(Notification):

    def notify(self, recipient, data):
        message = f"Transaction of Rs.{data['amount']} successful"
        print(f"SMS to {recipient}: {message}")


class SecurityEmailNotification(Notification):

    def notify(self, recipient, data):
        message = f"Security alert: Login from {data['location']}"
        print(f"Email to {recipient}: {message}")


class SecuritySMSNotification(Notification):

    def notify(self, recipient, data):
        message = f"Security alert: Login from {data['location']}"
        print(f"SMS to {recipient}: {message}")


# Client code

notification1 = TransactionEmailNotification()
notification1.notify("user@example.com", {"amount": 5000})

notification2 = TransactionSMSNotification()
notification2.notify("9876543210", {"amount": 5000})

notification3 = SecurityEmailNotification()
notification3.notify("user@example.com", {"location": "Hyderabad"})

notification4 = SecuritySMSNotification()
notification4.notify("9876543210", {"location": "Hyderabad"})