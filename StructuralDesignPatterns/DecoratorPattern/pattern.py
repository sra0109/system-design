'''the Decorator design pattern and Python's @decorator follow the same fundamental idea: 
wrapping something to extend its behavior without modifying its original implementation.'''

class Notifier:
    def send(self, message):
        print(f"Sending basic notification: {message}")

class NotifierDecorator(Notifier):
    def __init__(self, wrappee):
        self._wrappee = wrappee

    def send(self, message):
        self._wrappee.send(message)

class EmailDecorator(NotifierDecorator):
    def send(self, message):
        super().send(message)
        print(f"Sending EMAIL notification: {message}")

class SMSDecorator(NotifierDecorator):
    def send(self, message):
        super().send(message)
        print(f"Sending SMS notification: {message}")

class SlackDecorator(NotifierDecorator):
    def send(self, message):
        super().send(message)
        print(f"Sending SLACK notification: {message}")

# Basic notifier
basic_notifier = Notifier()

# Add email and SMS notifications
notifier_with_email = EmailDecorator(basic_notifier)
notifier_with_email_sms = SMSDecorator(notifier_with_email)
notifier_with_all = SlackDecorator(notifier_with_email_sms)

# Send message
notifier_with_all.send("System update at 9 PM.")
