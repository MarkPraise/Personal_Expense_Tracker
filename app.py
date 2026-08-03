from user import User
from expense import Expenses
import json
import datetime

def main():
    print("Welcome to the Expense tracker")

    while True:
        users_state = input("press 1 to Login, 2 to sign up or register a new account, AND any other key to QUIT ")

        match users_state:
            case "1":
                username = input("Enter your username: ")
                password = input("Enter your password: ")
                login(username, password)
                break
            case "2":
                register_new_user()
            case _:
                break

def is_authenticated(username,pwd):
    users = User.get_users()
    user = list(filter(lambda user: (username == user.get("username")) and pwd == str(user["password"]),users))

    return user != []   # If the intending user is an old User or already on the users file, it returns True or False otherwise

def display_result_filtered_by_date(results:list):
    display_date_results = list(map(lambda result: {"id":result["id"],"user_id":result["user_id"],"category":result["category"],"description":result["description"],"amount":result["amount"],"date":str(result["date"])},results))
    return json.dumps(display_date_results, indent=2)

def login(username, pwd):
    if is_authenticated(username,pwd):
        user = User.get_user(username,pwd)
        user_id = user.get("id")
        while True:
            expense_action = input(""" 
                            Enter the appropriate number to choose the action you want to perform.
                            1.) Record New expenses
                            2.) Search Expenses
                            3.) Spending Summaries
                            5.) Exit

                                    """)
            match expense_action:
                case "1":
                    while True:                       
                        try:
                            category = input("Enter the Expenses Category: ")
                            amount = input("Enter the amount spent: ")

                            Expenses.validate_category(category)
                            if not amount.isdigit():
                                print(f"{amount} is not a digit")
                                continue
                            break
                        except ValueError: invalid_category_message()

                    description = input("Enter a short description on what the money was spent on: ")
                    

                    expenses = Expenses(category,description,int(amount),user_id)
                    expenses.add_expense()
                    print("Recording of Expenses was Successful")
                    print(expenses)

                    continue_action = input("Press 1 to perform another action, Otherwise press any other key to QUIT: ")

                    if continue_action == "1":
                        continue
                    break
                case "2":
                    
                    search_action = input("""
                                Search Expenses by: 
                                1.) Category
                                2.) By Date
                                3.) Amount
                                4.) View all Expenses
                        """)

                    match search_action:
                        case "1":
                            while True:
                                category = input("Enter an expenses category: ")
                                try:
                                    Expenses.validate_category(category)
                                    break
                                except ValueError: invalid_category_message()
                            user_expenses_by_category = Expenses.get_user_expenses_by_category(user_id,category)
                            json_category = json.dumps(user_expenses_by_category, indent=2)
                            print(json_category)
                        case "2":
                            while True:
                                try:
                                    year = int(input("Enter Year(e.g 2026): "))
                                    month = int(input("Enter month(e.g '2' for February): "))
                                    day = int(input("Enter day: "))
                                    date:datetime = datetime.date(year,month,day)
                                    break
                                except ValueError:print("Kindly Enter a 4-digit Number for the year, a number between 1 and 12 for the month and a number between 1 and 31 or 1 -28 for February.")
                                except TypeError:print("One or more of your inputs is not a number.")

                            date_choice = input(
                                                    f"""
                                                        Enter the number that corresponds to your choice:
                                                        1.) Expenses after {str(date)}
                                                        2.) Expenses before {str(date)}
                                                        3.) Expenses on {str(date)}
                                                    """
                                                )
                            match date_choice:
                                                case "1":
                                                        print(display_result_filtered_by_date(Expenses.get_user_expenses_by_date(user_id,date,"af")))
                                                case "2":
                                                        print(display_result_filtered_by_date(Expenses.get_user_expenses_by_date(user_id,date,"bf")))
                                                case "3":
                                                        print(display_result_filtered_by_date(Expenses.get_user_expenses_by_date(user_id,date,"on")))

                        case "3":
                            while True:
                                try:
                                    amount = int(input("Enter an amount: "))
                                    break
                                except ValueError:
                                    print("Kindly, enter a number for Amount.")
                               
                            amount_choice = input(
                                f"""
                                    Enter the number that corresponds to your choice:
                                    1.) Expenses above {amount}
                                    2.) Expenses below {amount}
                                    3.) Expenses exactly equal to {amount}
                                """
                                )
                            match amount_choice:
                                case "1":
                                    user_expenses = Expenses.get_user_expenses_by_amount(user_id,amount,"gt")
                                    user_expense_json = json.dumps(user_expenses, indent=2)
                                    print(user_expense_json)
                                case "2":
                                    user_expenses = Expenses.get_user_expenses_by_amount(user_id,amount,"lt")
                                    user_expense_json = json.dumps(user_expenses, indent=2)
                                    print(user_expense_json)
                                case "3":
                                    user_expenses = Expenses.get_user_expenses_by_amount(user_id,amount,"et")
                                    user_expense_json = json.dumps(user_expenses, indent=2)
                                    print(user_expense_json)
                        case "4":
                            user_expenses = Expenses.get_user_expenses(user_id)
                            json_string = json.dumps(user_expenses, indent=2)
                            print(json_string)

                    
                    continue_action = input("Press 1 to perform another action, Otherwise press any other key to QUIT: ")
                    
                    if continue_action == "1":
                        continue
                    break
                case "3":
                    while True:
                        summary_options = input(
                            """
                                To get a summary of your expenses for one of the category, kindly choose one of the corresponding numbers:
                                1.) Total amount spent.
                                2.) Total amount spent in a particular category.
                                3.) Highest expense
                                4.) Number of expenses recored

                            """
                        )
                        if summary_options not in ["1","2","3","4"]:
                             continue
                        print(summary_action(summary_options,user_id))
                        break
                case "5":
                    break

    else:
        print("This account does not exist")
        register_new_user()


def summary_action(opt,user_id):
    expenses_amounts = list(map(lambda expense: int(expense["amount"]),Expenses.get_user_expenses(user_id)))
    match opt:
        case "1":
              return f" The total amount spent is {sum(expenses_amounts)}"
        case "2":
                while True:
                    try:
                        category = input("Enter the expenses category:  ")
                        Expenses.validate_category(category)
                        break
                    except ValueError:invalid_category_message()
                expenses_per_category = Expenses.get_user_expenses_by_category(user_id,category)

                amounts = list(map(lambda expense:int(expense["amount"]),expenses_per_category))

                return f"The total amount spent in this category: {category} is {sum(amounts)}"
        case "3":
              return f"The maximum you have spent is{max(expenses_amounts)}"
        case "4":
              return f"You have made {len(expenses_amounts)} expenses"



def invalid_category_message():
    print("Please Enter a valid Category.")
    print('The valid Categories are: Food,Transportation,Education,Entertainment,Bills,Health,Shopping')

def register_new_user():
    sign_up_bool = input("To open an account press 1, otherwise press any other key: ")
    if sign_up_bool == "1":
        first_name,last_name,password,username = get_new_user_data()
        while is_authenticated(username,password):  # this ensures each user has a unique combination of usename and passwords
            print("The Username you have choosen has been taken, Please choose a different username.")
            username = input("Please Enter a different username: ")
        User(first_name,last_name,password,username).sign_up()
    # else: return


def get_new_user_data()->tuple:
    first_name = input("Enter your First Name: ")
    last_name = input("Enter your Last Name: ")
    password = input("Enter your Password: ")
    username = input("Please Enter your favourite username: ")
    return first_name,last_name,password,username





if __name__== "__main__":
    main()