class Bus:
    def __init__(self,number,total_seat):
        self.number=number
        self.total_seat=total_seat
        self.booked_seat=0
    
    def available_seats(self):
        return self.total_seat - self.booked_seat
    
    def booked_seats(self,take_seats):
        if self.available_seats()>take_seats :
            self.booked_seat+=take_seats
            return True
        return False
    

class Passenger:
    def __init__(self,name,phone,bus):
        self.name=name
        self.phone=phone
        self.bus=bus


class Admin:
    def __init__(self,username,password):
        self.username=username
        self.password=password

    def login(self,user_input,pass_input):
        return self.username==user_input and self.password == pass_input
        

class BusSystem:
    def __init__(self):
        self.passenger_list = []
        self.bus_list =[]
        self.admin=Admin("shagor","1234")
        self.admin_log_in=False 
    
    def add_bus(self,number,total_seat):
        if self.admin_log_in:
          bus=Bus(number,total_seat)
          self.bus_list.append(bus)

    def show(self):
        if self.bus_list:
            for bus in self.bus_list:
                print(f"{bus.number} is bus")
        else:
            print("there is no bus")
    
    def find(self,number):
        for bus in self.bus_list:
            if bus.number==number:
                return bus
            return None

    def take_seat(self,name,phone,bus_number,amount):
        bus=self.find(bus_number)

        if bus:
          if bus.available_seats():
           passenger = Passenger(name,phone,bus_number)
           self.passenger_list.append(passenger)
           bus.booked_seats(amount)
        else:
            print("Sorry")

    def Admin_Menu(self):
        print("__ Admin __")
        print("1. ADD BUS")
        print("2. VIEW BUSES")
        print("3. LOGOUT")

        try:
            choice=int(input("Enter Your Choice - "))
            if choice==1:
                try:
                    number=int(input("Bus Number - "))
                    total_seats=int(input("Total Seats - "))
                    self.add_bus(number,total_seats)
                    print("Done")
                except ValueError:
                    print("Invalid Number")
            

            elif choice==2:
                self.show()
            
            elif choice==3:
                self.admin_log_in=False
                print("Logout Done")
                self.menu()
                
            else:
                print("Wrong Number")

            
        except ValueError:
            print("Invaild Number")

    def menu(self):
     while True:
        print("__ User Menu __")
        print("1. Admin Login")
        print("2. View Buses")
        print("3. Book Ticket")
        print("4. Exit")

        try:
            choice=int(input("Enter Your Choice - "))
            if choice==1:
                name=input("Enter Username - ")
                password=input("Enter Password - ")
                if self.admin.login(name,password):
                    self.admin_log_in=True
                    self.Admin_Menu()
                else:
                    print("You Are Not Admin")
            
            elif choice==2:
                for bus in self.bus_list:
                    print(f"{bus.number} have {bus.available_seats()}")
            elif choice==3:
                try:
                 names=input("Enter Your Name - ")
                 phone=input("Enter Your Phone Number - ")
                 bus_number=int(input("Enter Your Bus Number - "))
                 amount=int(input("Enter Total Seat Number - "))
                 self.take_seat(names,phone,bus_number,amount)
                 print("Done")
                except ValueError:
                    print("sorry")
            elif choice ==4:
                print("Thank You, Bye!")
                break



        except ValueError:
            print("Wrong Number")

shagor=BusSystem()
shagor.menu()

        

        
        

        