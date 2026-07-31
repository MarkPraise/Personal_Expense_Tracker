import datetime
class Expenses:
    categories:list = ["Food","Transportation","Education","Entertainment","Bills","Health","Shopping"]
    def __init__(self,category,desc,amount):
        self.validate_category(category)   # Validates the category to ensure the correct one is only choosen

        self.date = datetime.datetime.now().date()
        self.category:list = category
        self.description:str = desc
        self.amount:int = amount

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