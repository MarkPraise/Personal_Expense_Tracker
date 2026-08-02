import json

class User:
    def __init__(self,first_name:str,last_name:str,pwd,username:str):
        self.first_name = first_name.capitalize()
        self.last_name = last_name.capitalize()
        self.password = pwd
        self.id = len(self.get_users())+1
        self.username= username

    @staticmethod
    def get_users(): 
        with open("users.json") as users_file:
            try:
                return json.load(users_file)
            except json.decoder.JSONDecodeError:
                return []

    def sign_up(self):
        user = {
            "username":self.username,
            "id":self.id,
            "first_name":self.first_name,
            "last_name":self.last_name,
            "password":self.password
            }
        users = self.get_users()
        users.append(user)
        with open("users.json","a") as users_file:
            users_file.truncate(0)
            json.dump(users,users_file,indent=2)
