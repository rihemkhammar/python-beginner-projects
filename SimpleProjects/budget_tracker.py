import json

def add_expense(expenses, description, amount):
    expenses.append({"description": description,"amount": amount})
    print(f"Added expense: {description}, Amount: {amount}")

def get_total_expenses(expenses):
    sum = 0
    for expense in expenses:
        sum += expense["amount"]
    return sum    

def get_balance(budget,expenses):
    return budget - get_total_expenses(expenses)

def show_budget_details(budget, expenses): 
    print(f"Total budget: {budget}")
    print("Expenses")
    for expense in expenses:
        print(f"{expense['description']}: {expense['amount']}")
    print(f"Total Spend: {get_total_expenses(expenses)}")
    print(f"Remaining Buget: {get_balance(budget,expenses)}")

def load_budget_data(filepath):
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
            return data["initial_budget"], data["expenses"]
    except(FileNotFoundError, json.JSONDecodeError):
        return 0, []    

def save_budget_details(filepath, initial_budget, expenses):
    data ={
        'initial_budget' : initial_budget,
        'expenses' : expenses
    }
    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)


def main():
    print("welcome to the budget age")
    filepath ='buget_data.json'
    initial_budget , expenses = load_budget_data(filepath)
    initial_budget = float(input("Please enter your initial budget:")) if initial_budget == 0 else 0.0
    budget = initial_budget
    expenses =[]

    while True:
        print('\n what would you like to do')
        print('1. Add an expense')
        print('2.Show budget details')
        print('3. Exit')
        choice = input("Enter your choice(1/2/3):")

        if choice =="1":
            description = input("Enter expense description:")
            amount = float(input('Enter expense amount:'))
            add_expense(expenses, description, amount)
        elif choice =="2":
            show_budget_details(budget, expenses)
        elif choice =="3":
            save_budget_details(filepath, initial_budget , expenses)
            print("Exiting Buget app. Goodbye") 
            break
        else:
            print("Invalid choise, please choose again") 

if __name__ == "__main__":
    main()  



    