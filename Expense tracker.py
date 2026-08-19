import datetime
def get_number(prompt):
  """keep asking till user type valid number"""
  while True :
    try :
      number = int(input(prompt))
      if number < 0:
       print("Number cannot be Negative! try again")
       continue
      return number
    except:
      print("Invalid! please enter number only")
def get_text(prompt):
  while True:
    try:
      text = input(prompt).lower().strip()
      if text =="":
        print("cannot be empty! try again")
      else:
        return text
    except: 
      print("invalid! please enter text only")
def load_data():
  expenses ={}
  try:
    file = open("expenses.csv", "r")
    id_num = 1
    for line in file:
      date, category, amount, description = line.strip().split(",")
      expenses[id_num] = {"date": date, "category": category, "amount": int(amount), "description": description}
      id_num += 1
    file.close()
    print("loaded", len(expenses),"expenses from file")
  except:
    print("no saved file found, starting fresh!")
  return expenses
def save_data(expenses):
  file = open("expenses.csv", "w")
  for id_num, data in expenses.items():
    file.write(data["date"] + "," + data["category"] + "," + str(data["amount"]) + "," + data["description"] + "\n")
  file.close()
def show_all(expenses):
  if len(expenses)== 0:
    print("no expenses yet")
    return
  print("\n---ALL EXPENSES---")
  print("ID".ljust(4),"Date".ljust(12),"category".ljust(12),"amount".ljust(8),"description")
  print("-"*60)
  total = 0
  for id_num, data in expenses.items():
    print(str(id_num).ljust(4), data["date"].ljust(12),data["category"].ljust(12),("$" + str(data["amount"])).ljust(8), data["description"])
    total += data["amount"]
  print("-"*60)
  print("TOTAL SPENT: $", total)
def expense_report(expenses):
  if len(expenses) == 0:
    print("no expenses yet")
    return
  report = {}
  for data in expenses.values():
    cat = data["category"]
    report[cat] = report.get(cat, 0) + data["amount"]
  print("\n---SPENT BY CATEGORY---")
  for cat, amount in report.items():
    print(cat.ljust(12), ": $", amount)
expenses = load_data()
next_id = len(expenses) + 1
while True:
  print("\n1. Add Expense")
  print("2. Show All Expenses")
  print("3. Delete Expense")
  print("4. Expense Report")
  print("5. Export to Csv")
  print("6. Save & Exit")
  choice = input("Enter choice 1-6: ")
  if choice == "1":
    date = datetime.date.today().strftime("%Y-%m-%d") #auto todays date
    category = get_text("enter category food/transport/data/school: ")
    amount = get_number("enter amount: ")
    description = get_text("enter description: ")
    expenses[next_id] = {"date": date, "category": category, "amount": amount, "description": description}
    save_data(expenses)
    print("expenses added! ID:", next_id)
    next_id += 1
  elif choice == "2":
    show_all(expenses)
  elif choice == "3":
    show_all(expenses)
    delete_id = get_number("enter ID to delete: ")
    if delete_id in expenses:
      del expenses[delete_id]
      save_data(expenses)
      print("expense deleted!")
    else:
      print("ID not found")
  elif choice == "4":
    expense_report(expenses) 
  elif choice == "5":
    save_data(expenses) # same as saving
    print("exported to expenses csv ✅ open with excel")
  elif choice == "6":
    save_data(expenses)
    print("data saved! thank you for using expense tracker bye👋")
    break 
  else:
    print("invalid choice, enter 1-6")