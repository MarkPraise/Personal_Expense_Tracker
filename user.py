import json

class User:
    def __init__(self,first_name:str,last_name:str,pwd:str,username:str):
        self.first_name = first_name.capitalize()
        self.last_name = last_name.capitalize()
        self.password = pwd
        self.assign_id()
        self.username= username


    def assign_id(self):
        users_id = list(map(lambda user: user.get("id") ,self.get_users()))

        i = 0
        id = len(users_id)+1
        while id in users_id:
            i+=1
            id+=1
        self.id = id

    @staticmethod
    def get_users()->list: 
        with open("users.json") as users_file:
            try:
                return json.load(users_file)
            except json.decoder.JSONDecodeError:
                return []

    @classmethod
    def get_user(cls,username,password)->dict:
        user = list(filter(lambda user: user.get("username")==username and str(user.get("password"))==password, cls.get_users()))[0]
        
        return user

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
