from abc import ABC, abstractmethod

class DeliveryChannel(ABC):
    @abstractmethod
    def send(self, message):
        pass 

class Email(DeliveryChannel):
    def send(self, message):
        print(f"{message} \n Message is sent via Email")

class Whatsapp(DeliveryChannel):
    def send(self, message):
        print(f"{message} \n Message is sent via Whatsapp")

class SMS(DeliveryChannel):
    def send(self, message):
        print(f"{message} \n Message is sent via SMS")

from abc import ABC, abstractmethod


class Notification(ABC):

    def __init__(self, delivery_channel):
        self.delivery_channel = delivery_channel

    @abstractmethod
    def notify(self, data):
        pass


class TransactionalNotification(Notification):

    def notify(self, data):
        message = (
            f"Your payment of Rs.{data['amount']} was successful. "
            f"Transaction ID: {data['transaction_id']}. "
            "Thank you for your payment."
        )
        self.delivery_channel.send(message)


class SecurityNotification(Notification):

    def notify(self, data):
        message = (
            f"Security Alert: A new login was detected "
            f"from {data['location']}. "
            "If this was not you, please change your password."
        )
        self.delivery_channel.send(message)

whatsapp = Whatsapp()
tran_msg = SecurityNotification(whatsapp)
data = {
    "location": "Hyd"
}
tran_msg.notify(data)



