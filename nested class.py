
from datetime import date

class Student:
    def __init__(self):
        self.name=input("Enter your Name : ")
        self.dob=self.DOB()

    def show(self):
        print("Name is ",self.name)
        self.dob.show()
        self.calc_age()

    def calc_age(self):
        today=date.today()
        dob=date(self.dob.year,self.dob.month,self.dob.date)
        age=(today-dob).days # print total days
        year=age//365  #convert total days in to year
        month=(age%365)//30 # convert month
        days=(age%365)%30  #days
        print(f"Age is :{year}years {month}month {days}days (Approx Value)")
        
    class DOB:
        def __init__(self):
            self.date=int(input("Enter your date of dob : "))
            self.month=int(input("Enter your Month of dob : "))
            self.year=int(input("Enter your year of dob : "))

        def show(self):
            dob=(self.year,self.month,self.date)
            print(f"your date of birth is : {self.date}/{self.month}/{self.year}")
        
s=Student()
s.show()















