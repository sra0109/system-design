from abc import ABC , abstractmethod
import uuid
from datetime import datetime

class Vehicle(ABC):
    def __init__(self, vehicle_id):
        self.vehicle_id = vehicle_id

    def __str__(self):
        return self.vehicle_id
    
    @abstractmethod
    def vehicle_type(self):
        pass

class MotorCycle(Vehicle):
    def __init__(self, vehicle_id):
        super().__init__(vehicle_id)

    def vehicle_type(self):
        return 2


class Car(Vehicle):

    def __init__(self, vehicle_id):
        super().__init__(vehicle_id)

    def vehicle_type(self):
        return 4


class Ticket:
    def __init__(self):
        self.tickets = {}
        

    def get_ticket_id(self, parking_spot, vehicle):
        entry_time = self.get_current_time()
        ticket_id = uuid.uuid4()
        self.tickets[ticket_id] = {
            "parking_spot": parking_spot,
            "vehicle_id": vehicle.vehicle_id,
            "vehicle_type": vehicle.vehicle_type,
            "entry_time": entry_time,
            "exit_time": "",
            "cost": ""
        }
        return ticket_id

    def get_current_time(self):
        time = datetime.now()
        return time

class ParkingSpot:
    def __init__(self, parking_type, floor):
        self.parking_type = parking_type
        self.parking_spot_id = self.get_spot_id()
        self.ticket_id = None 
        self.vehicle_id = None
        self.floor = floor
        self.occupied = False

    def __str__(self):

        return f"""
                parking_type = {self.parking_type} \n
                parking_spot_id = {self.parking_spot_id} \n
                ticket_id = {self.ticket_id} \n
                vehicle_id = {self.vehicle_id} \n
                floor = {self.floor} \n
                occupied = {self.occupied} \n \n
            """



    def get_spot_id(self):
        id = uuid.uuid4()
        return id
    
    def is_occupied(self):
        return self.occupied 

    def occupy_spot(self, ticket_id, vehicle_id):
        self.ticket_id = ticket_id
        self.vehicle_id = vehicle_id
        self.occupied = True
        return self

    def vacate(self):
        self.occupied = False
        self.ticket_id = None 
        self.vehicle_id = None 

class ParkingManager:
    def __init__(self, ticket):
        self.parking_spots = []
        parking_floor = [1,1,1,1,1,2,2,2,2,2]

        for i in range(len(parking_floor)):
            type = 2 if i%2 == 0 else 4
            self.parking_spots.append(
                ParkingSpot(type ,parking_floor[i])
            )
        self.ticket = ticket
        self.occupied_history = {}
        self.available_spots = len(self.parking_spots)

    def __str__(self):
        result_str= ''
        for i in self.parking_spots:
            result_str += f"""parking_type = {i.parking_type} \n
                        parking_spot_id = {i.parking_spot_id} \n
                        ticket_id = {i.ticket_id} \n
                        vehicle_id = {i.vehicle_id} \n
                        floor = {i.floor} \n
                        occupied = {i.occupied} \n \n"""
        return result_str

    def check_available_spots(self, vehicle_type):
        if self.available_spots != 0:
            for spot in self.parking_spots:
                if not spot.is_occupied() and spot.parking_type == vehicle_type:
                    return spot
        return None

    def book_spot(self, vehicle):
        spot = self.check_available_spots(vehicle.vehicle_type())
        if spot is not None:
            ticket_id = self.ticket.get_ticket_id(spot, vehicle)
            spot.occupy_spot(ticket_id, vehicle.vehicle_id)
            self.available_spots -= 1
            print(f"Parking spot is occupied by vehicle {vehicle}")
            print(spot)
            return ticket_id 
        
        return "No Spots available"

    def vacate_spot(self, ticket_id):
        if ticket_id in self.ticket.tickets:
            obj = self.ticket.tickets.get(ticket_id)
            parking_spot = obj["parking_spot"]
            obj["exit_time"] = datetime.now()
            total_cost = self.calculate_price(obj["vehicle_type"], obj["entry_time"], obj["exit_time"])
            obj["cost"] = total_cost
            parking_spot.vacate()
            self.available_spots += 1
            self.occupied_history[ticket_id] = obj 
            del self.ticket.tickets[ticket_id]
            return total_cost
            
        return "Ticket id is invalid"

    def calculate_price(self, vehicle_type, entry_time, exit_time):
        if vehicle_type() == 2:
            cost = 30 
        if vehicle_type() == 4: 
            cost = 50 
        
        duration = datetime.now() - entry_time 
        hours = duration.total_seconds() / 3600
        total_cost = cost * hours 
        return total_cost

# Strategy design Pattern 
class Payment(ABC):
    @abstractmethod
    def pay(self, cost):
        pass

class UPIPayment(Payment):
    def pay(self, cost):
        print(f"{cost} - Payment is done via UPI") 

class CardPayment(Payment):
    def pay(self, cost):
        print(f"{cost} - Payment is done via Card")


#Facade design Pattern
class ParkingLot:
    def __init__(self):
        self.ticket = Ticket()
        self.tickets_list = self.ticket.tickets
        self.parking_manager = ParkingManager(self.ticket)

    def print_parking_lot(self):
        print(self.parking_manager)

    def park_vehicle(self, vehicle):
        ticket_id = self.parking_manager.book_spot(vehicle=vehicle)
        print(f"Ticket id {ticket_id} for vehicle {vehicle.vehicle_id}")
        if ticket_id is not None:
            return ticket_id
        else:
            return "Parking spots not available"
        
    def unpark_vehicle(self, ticket_id, payment: Payment):
        if ticket_id not in self.tickets_list:
             print("Invalid ticket id")
             return 
        cost = self.parking_manager.vacate_spot(ticket_id)
        payment.pay(cost)





def main():
    parking_lot = ParkingLot()
    vehicle_id_2 = "AP30 1066"
    vehicle_2 = Car(vehicle_id = vehicle_id_2)
    ticket_id_2 = parking_lot.park_vehicle(vehicle_2)
    print(f"Ticket id {ticket_id_2} for vehicle {vehicle_2}")

    vehicle_id = "AP30 1064"
    vehicle = MotorCycle(vehicle_id = vehicle_id)
    ticket_id = parking_lot.park_vehicle(vehicle)
    print(f"Ticket id {ticket_id} for vehicle {vehicle}")
    # parking_lot.print_parking_lot()
            
    parking_lot.unpark_vehicle(ticket_id, UPIPayment())
    parking_lot.unpark_vehicle(ticket_id, CardPayment())


main()

