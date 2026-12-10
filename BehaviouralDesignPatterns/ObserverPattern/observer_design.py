#normal design of observer pattern
from abc import ABC, abstractmethod

class Subject(ABC):
    @abstractmethod
    def add_user(self, userid):
        pass

    @abstractmethod
    def remove_user(self, userid):
        pass

    @abstractmethod
    def notify_user(self, weather):
        pass

class Users(Subject): #Concrete Subjects
    def __init__(self):
        self.userlist =[]

    def add_user(self, userid):
        self.userlist.append(userid)
    
    def remove_user(self, userid):
        n = len(self.userlist)
        for i in range(n):
            if self.userlist[i] == userid:
                self.userlist.remove(userid)
                break
    
    def notify_user(self, weather):
        for i in self.userlist:
            print(f"Sending message to {i} - weather is - {weather}")

class Weather:
    def updateWeather(self, type, u):
        u.notify_user(type)

users = Users()
users.add_user(1)
users.add_user(2)
users.add_user(3)

w = Weather()
w.updateWeather('sunny', users)

users.remove_user(2)
w.updateWeather('rainy', users)



        


