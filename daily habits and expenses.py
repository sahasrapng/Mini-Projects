import datetime
import json
import os
from collections import defaultdict

class DailyTracker:
    def __init__(self, filename='daily_data.json'):
        self.filename = filename
        self.data = self.load_data()
        self.today = datetime.date.today().isoformat()
        
    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return {}
    
    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_expense(self, amount, category="Other"):
        if self.today not in self.data:
            self.data[self.today] = {"expenses": [], "habits": {}}
        
        expense = {"amount": float(amount), "category": category, 
                  "time": datetime.datetime.now().strftime("%H:%M")}
        self.data[self.today]["expenses"].append(expense)
        self.save_data()
        print(f"✅ Added ₹{amount} ({category})")
    
    def log_habit(self, habit_name, status="done"):
        if self.today not in self.data:
            self.data[self.today] = {"expenses": [], "habits": {}}
        
        self.data[self.today]["habits"][habit_name] = status
        self.save_data()
        print(f"✅ {habit_name}: {status}")
    
    def show_today(self):
        if self.today not in self.data:
            print("📅 No data for today yet!")
            return
        
        day_data = self.data[self.today]
        print(f"\n📅 TODAY ({self.today})")
        print("=" * 40)
        
        expenses = day_data.get("expenses", [])
        total_spent = sum(e["amount"] for e in expenses)
        print(f"💰 Total Spent: ₹{total_spent:.2f}")
        
        if expenses:
            cat_total = defaultdict(float)
            for e in expenses:
                cat_total[e["category"]] += e["amount"]
            
            print("By Category:")
            for cat, amt in cat_total.items():
                print(f"  {cat}: ₹{amt:.2f}")
        
        habits = day_data.get("habits", {})
        print(f"\n✅ Habits ({len([h for h in habits.values() if h=='done'])}/{len(habits)})")
        for habit, status in habits.items():
            emoji = "✅" if status == "done" else "⏳"
            print(f"  {emoji} {habit}")
    
    def show_weekly(self):
        week_ago = (datetime.date.today() - datetime.timedelta(days=7)).isoformat()
        total_weekly = 0
        
        print(f"\n📊 WEEKLY SUMMARY (last 7 days)")
        print("=" * 40)
        
        for date in sorted(self.data.keys(), reverse=True):
            if date < week_ago:
                continue
            expenses = self.data[date].get("expenses", [])
            daily_total = sum(e["amount"] for e in expenses)
            total_weekly += daily_total
            print(f"{date}: ₹{daily_total:.2f}")
        
        print(f"📈 Total Weekly: ₹{total_weekly:.2f}")

def main():
    tracker = DailyTracker()
    
    while True:
        print("\n📋 DAILY TRACKER MENU")
        print("1. Add Expense")
        print("2. Log Habit")
        print("3. Show Today")
        print("4. Show Weekly")
        print("5. Exit")
        
        choice = input("\nChoose (1-5): ").strip()
        
        if choice == '1':
            amount = input("Amount: ")
            category = input("Category (or Enter for 'Other'): ").strip() or "Other"
            tracker.add_expense(amount, category)
            
        elif choice == '2':
            habit = input("Habit name: ")
            status = input("Status (done/skip): ").strip().lower() or "done"
            tracker.log_habit(habit, status)
            
        elif choice == '3':
            tracker.show_today()
            
        elif choice == '4':
            tracker.show_weekly()
            
        elif choice == '5':
            print("👋 See you tomorrow!")
            break

if __name__ == "__main__":
    main()
    {
  "2025-12-26": {
    "expenses": [
      {
        "amount": 4000.0,
        "category": "3",
        "time": "13:31"
      }
    ],
    "habits": {}
  }
}