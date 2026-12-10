
# Our application expects this interface
class PaymentProcessor:

    def pay(self, amount):
        pass


# Third-party payment gateway
class ThirdPartyPayment:
    
    def make_payment(self, amount):
        print(f"Processing payment of Rs.{amount}")


# Client code
payment = ThirdPartyPayment()

# This won't work!
payment.pay(1000)
