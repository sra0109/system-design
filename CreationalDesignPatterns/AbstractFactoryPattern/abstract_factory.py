'''Suppose you have:
- AWSFactory creates AWSAuthentication and AWSUploader.
- AzureFactory creates AzureAuthentication and AzureUploader.
Would you choose Factory Method or Abstract Factory? And why?

abstract factory
Correct! Abstract Factory


Because:
- AWSFactory creates a family of AWS-related products.
- AzureFactory creates a family of Azure-related products.
- Each factory ensures that the authentication and uploader belong to the same provider.
- The client can switch providers without changing its business logic.
You've understood the core difference.
'''
from abc import ABC, abstractmethod


# 1. Abstract products
class Button(ABC):
    @abstractmethod
    def render(self):
        pass


class Checkbox(ABC):
    @abstractmethod
    def render(self):
        pass


# 2. Windows products
class WindowsButton(Button):
    def render(self):
        print("Rendering Windows Button")


class WindowsCheckbox(Checkbox):
    def render(self):
        print("Rendering Windows Checkbox")


# 3. Mac products
class MacButton(Button):
    def render(self):
        print("Rendering Mac Button")


class MacCheckbox(Checkbox):
    def render(self):
        print("Rendering Mac Checkbox")


# 4. Abstract Factory
class UIFactory(ABC):

    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_checkbox(self):
        pass


# 5. Concrete Windows Factory
class WindowsFactory(UIFactory):

    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckbox()


# 6. Concrete Mac Factory
class MacFactory(UIFactory):

    def create_button(self):
        return MacButton()

    def create_checkbox(self):
        return MacCheckbox()


# 7. Client code
def create_ui(factory):

    button = factory.create_button()
    checkbox = factory.create_checkbox()

    button.render()
    checkbox.render()


# Choose operating system
os_type = "windows"

if os_type == "windows":
    factory = WindowsFactory()
else:
    factory = MacFactory()

create_ui(factory)
