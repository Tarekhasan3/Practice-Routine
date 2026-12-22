import json 
import getpass
import pwinput
d = []
class P_M:
    def __init__(self,):
        try:
            with open("Master.txt","r")as f:
                d = json.load(f)
                print("Master key pls")
        except:
            Master = getpass.getpass("Criat a Master Password: ")
            u = {"Master": Master}
            with open("Master.txt","w") as f:
                json.dump(u,f)
        
    def add(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
        try:
            with open("Account.txt","r")as f:
                d = json.load(f)
        except:
            d = []
        al = False
        for ac in d:
            if ac["Account"]==a and ac["UserName"]==b and ac["Password"]==c:
                al=True
                break
        if al == True:
            print("This Account alredi seved hiar")
        else:
            d.append({"Account": self.a, "UserName": self.b, "Password": self.c})
            with open("Account.txt", "w") as f:
                json.dump(d,f)
            print("Account seved")

    def search(self):
        S = input("Enter Your Account Name: ")
        try:
            with open("Account.txt", "r") as f:
                t = json.load(f)
                m = False
                for acn in t:
                    if acn["Account"] == S and m == False:
                        m = True
                        print("Account:",acn['Account'],"UserName:",acn['UserName'],"Password",acn['Password'])
                if m == False:
                        print(S,"This Account Not Seve")
        except FileNotFoundError:
            print("This File is Not Avelabll")

    def View_all(self):
        try:
            with open("Account.txt", "r") as f:
                t = json.load(f)
                for acn in t:
                    print(f"Account: {acn['Account']}UserName: {acn['UserName']} Password{acn['Password']}")
        except FileNotFoundError :
            print("file is not avalaboll")

    def delete(self):
        j = input("Enter Your Account Name: ")
        s = []
        try:
            with open("Account.txt", "r") as f:
                t = json.load(f)
                e = False
                for acn in t:
                    if acn["Account"] == j:
                        e = True
                        print(j,"This Account is Deleted Sacsespuly")
                    else:
                        s.append(acn)
                if e == False:
                    print(j,"This Accont is Not Hear")
                with open("Account.txt","w")as f:
                            json.dump(s,f)
        except FileNotFoundError:
            print("This File is Not Avelabll")

u = P_M()
ps = True
while ps==True:
    Ms = getpass.getpass("Enter Master Password: ")
    with open("Master.txt","r")as f:
        s = json.load(f)
    if s["Master"] == Ms:
        while True:
            print("1.Add Account \n2.Search Account \n3.View All \n4.Delete Account \n5.Exet")
            chus = input("Chus a Namber: ")
            if chus == "1":
                a = input("Enter Your Account Name: ")
                b = input("Enter Your UserName: ")
                c = pwinput.pwinput("Enter Your Password: ")
                u.add(a,b,c)
            elif chus == "2":
                u.search()
            elif chus == "3":
                u.View_all()
            elif chus == "4":
                u.delete()
            elif chus == "5":
                print("Thenk You")
                ps = False
                break
            else:
                print("This namber is not hear")
    elif Ms == "q":
        break
    else:
        print("Master Password is not mesh, pls try agein,\nif you want to exit,type: q ")