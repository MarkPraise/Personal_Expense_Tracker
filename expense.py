import datetime
import json
from user import User


class Expenses:
    categories:list = ["Food","Transportation","Education","Entertainment","Bills","Health","Shopping"]

    def __init__(self,category,desc,amount,user_id):
        self.validate_category(category)   # Validates the category to ensure the correct one is only choosen
        self.user_id = user_id
        self.date = datetime.datetime.now().date()
        self.category:list = category
        self.description:str = desc
        self.amount:int = amount
        self.id:int = self.count_of_expenses()+1

    def __str__(self):
        return f"""
                    Date:{self.date}
                    Category:{self.category}
                    Description:{self.description}
                    Amount:{self.amount}
                """
    @classmethod
    def validate_category(cls,category):
        if category.capitalize() not in cls.categories:
                    raise ValueError("Invalid category Choosen")

    def count_of_expenses(self)->int:
          with open("expenses.json","r") as exp_file:
                try:
                    return len(json.load(exp_file))
                except json.decoder.JSONDecodeError:
                    return 0

    def add_expense(self):
        with open("expenses.json","a") as file:
            expense = {
                        "id":self.id,
                        "user_id":self.user_id,
                        "category":self.category,
                        "description":self.description,
                        "amount":self.amount,
                        "date":str(self.date)
                    }
            
            #If the expenses.json file is empty
            if not self.count_of_expenses():               
                json.dump([expense],file,indent=2)
                              
            # if the expenses.json is not empty
            else:
                expenses_json_list:list = self.get_expenses()
                if self.duplicates_exist():                
                    duplicate_action = input(f"""
                                You performed a similar expenses on the {self.date}, PRESS:
                                -- 1 If you intend to continue.
                                -- Any other key to cancel the action.     
                            """)
                    if duplicate_action == "1":                 
                        expenses_json_list.append(expense)
                        file.truncate(0)
                        json.dump(expenses_json_list,file,indent=2)
                else:
                    expenses_json_list.append(expense)
                    file.truncate(0)
                    json.dump(expenses_json_list,file,indent=2)
                     
                
    @staticmethod
    def get_expenses():
         with open("expenses.json","r") as expenses_json:
              return json.load(expenses_json)

    @classmethod
    def get_user_expenses(cls,user_id):
        return list(filter(lambda expense: expense["user_id"] == user_id ,cls.get_expenses()))


    
    @classmethod
    def str_date_to_yymmdd(cls,date:str):
        year,month,day = date.split("-")
        return  datetime.date(int(year),int(month),int(day))

    @classmethod
    def get_user_expenses_by_date(cls,user_id,date,metric):
        user_expense:list = cls.get_user_expenses(user_id)
    
        user_expense:list = list(map(lambda expense:{"id":expense["id"],"user_id":expense["user_id"],"category":expense["category"],"description":expense["description"],"amount":expense["amount"],"date":cls.str_date_to_yymmdd(expense["date"])},user_expense))
        match metric:
            case "af":                
                return list(filter(lambda expense: expense["date"] > date,user_expense))
            case "bf":
                return list(filter(lambda expense: expense["date"] < date,user_expense))
            case "on":
                  return list(filter(lambda expense: expense["date"] == date,user_expense))
        
    
    @classmethod
    def get_user_expenses_by_category(cls,user_id,value):
         user_expenses = cls.get_user_expenses(user_id)

         return list(filter(lambda expense: expense["category"] == value ,user_expenses))
    
    @classmethod
    def get_user_expenses_by_amount(cls,user_id,amount,metric):
        expenses = cls.get_user_expenses(user_id)
        match metric:
            case "gt":
                  return list(filter(lambda expense: int(expense["amount"]) > amount, expenses))
            case "lt":
                return list(filter(lambda expense:int(expense["amount"]) < amount, expenses))
            case "et":
                return list(filter(lambda expense:int(expense["amount"]) == amount, expenses))

    def duplicates_exist(self)->bool:
        expenses = self.get_expenses()
        duplicates = list(filter(lambda ex:ex["category"]==self.category and ex["description"] == self.description and ex["amount"]== self.amount, expenses))

        return len(duplicates)!=0


if __name__=="__main__":
    expense = Expenses("Entertainment","Mind your language",160000)
    print(expense)
    expense.add_expense()
