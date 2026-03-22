import random
import time
from datetime import date
class DailyTracker():
    def __init__(self):
      self.totalburn=0
      self.totalcal=0
      self.bmr=0
      self.today=date.today()

    def dailytip(self):
      tip=["swap your snacks with halthy ones","take a deep breath and think if u r hungry or not ","did u exercise .if not go for a quick walk",
           "stay active"]
      print(random.choice(tip))
    def calorieIntake(self):
         calorie=int(input("calorie intake:"))
         self.totalcal+=calorie
         print(f"todays calorie intake: {self.totalcal}")
          
    def calburned(self):
         burned=int(input("calorie burned :"))
         self.totalburn+=burned
         print(f"calories you burned today { self.totalburn}")
       
    def bmr_cal(self):
      gen=input("your gender(f/m):")
      weight=float(input("your new weight"))
      age=float(input("your age :"))
      height=float(input("your height:"))
      if gen=="f":
         self.bmr=655.1+(9.563*weight)+(1.850*height)-(4.676*age)
      elif gen=="m":
         self.bmr=66.47+(13.75*weight)+(5.003*height)-(6.755*age)
     
      print("1 . no exercise")
      print("2.light active")
      print("3.moderate")
      print("4.very active")
      choice=(input("choose how do u exercise from 1-4:")).strip()
      if choice =="1":
         self.bmr*=1.2
      elif choice =="2":
         self.bmr*=1.375
      elif choice=="3":
         self.bmr*=1.55
      elif choice =="4":
         self.bmr*=1.725
      else:
         print(" u have not entered the number from the above option ")
         return
      print (f"your daily calorie meter is :{self.bmr:.0f}")

    def cneed(self):
        loose = input("Did you lose weight? (y/n): ")
        if loose == "y":
            weight = float(input("Your new weight (kg): "))
            self.bmr_cal()
        elif loose == "n":
            need=self.totalcal-self.totalburn 
            if self.bmr>0:
               calories_needed=self.bmr-need
               print(f"calories needed:{calories_needed}")
            else:
              print("check ur bmr")
         
    def main(self):
      track=DailyTracker()
      while True:
         print("1 . daily tips")
         print("2.CAlORIE INTAKE")
         print("3.CALORIES NEEDED")
         print("4.CALORIES BURNED")
         print("5.bmr calculation")
         print("6. exit")

         num=int(input("choose from 1-5:"))
         if num== 1:
            track.dailytip()
         elif num==2:
            track.calorieIntake()
         elif num==4:
            track.calburned()
         elif num==3:
            track.cneed()
         elif num==5:
            track.bmr_cal()
         elif num==6:
            print(" exit")
            break
         else:
            print("what re!")

if __name__ == "__main__":
   tracker = DailyTracker()
   tracker.main()

 