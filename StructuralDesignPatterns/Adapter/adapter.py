'''
In my application, I'm using a third-party API that returns data in a Pandas DataFrame format.
 However, my application uses Polars for data processing. 
 So, instead of modifying the third-party API or changing my existing business logic, I can implement an Adapter Design Pattern.
   The adapter will convert the Pandas DataFrame returned by the API into a Polars DataFrame.
     This allows my application to work with a consistent data format without being tightly coupled to the third-party API's implementation.'''

class PaymentProcessor:

    def pay(self, amount):
        raise NotImplementedError


# Third-party payment gateway
class ThirdPartyPayment:

    def make_payment(self, amount):
        print(f"Processing payment of Rs.{amount}")


# Adapter
class PaymentAdapter(PaymentProcessor):

    def __init__(self, third_party_payment):
        self.third_party_payment = third_party_payment

    def pay(self, amount):
        # Translate pay() into make_payment()
        self.third_party_payment.make_payment(amount)


# Client code
third_party = ThirdPartyPayment()

payment = PaymentAdapter(third_party)

payment.pay(1000)
