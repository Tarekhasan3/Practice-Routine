import json
import csv
def P_E_T():
        hisab = []
        while True:
            print("1. Add transaction")
            print("2. View all transaction")
            print("3. View Summary")
            print("4. delete transaction")
            print("5. Export to CSV")
            print("6. Exit")
            choice = input("Enter Choice: ")

            if choice == "1":
                try:
                    with open ("expenses_2025-06-09.json","r")as f:
                        hisab = json.load(f)
                except:
                     hisab = []
                s = input("Enter Your khoros name: ")
                try:
                    p = float(input("Enter Your prize name: "))
                    if p<= 0:
                        print("Amount must be positive!")
                        continue
                except ValueError:
                    print("please Enter a Valid number!")
                c = input("Enter Your Category name: ")
                hisab.append({"dam": p, "name": s, "category": c})
                with open ("expenses_2025-06-09.json","w")as f:
                    json.dump(hisab,f)

            elif choice == "2":
                try:
                    with open ("expenses_2025-06-09.json","r")as f:
                        w = json.load(f)
                except:
                    w=[]
                for ekta in w:
                    print("name:",ekta["name"],"dam:",ekta["dam"],"category:",ekta["category"])

            elif choice == "3":
                try:                 
                    with open ("expenses_2025-06-09.json","r")as f:
                        w = json.load(f)
                    d = []
                    for one in w:
                        d.append(int(one["dam"]))
                        print(one["category"],one["dam"])
                    print(sum(d))                    
                except:
                    print("no list")

            elif choice == "4":
                try:
                    s = input("Enter delet khoros name: ")
                    with open ("expenses_2025-06-09.json","r") as f:
                        w = json.load(f)
                    now = []
                    avalevall = False
                    for o in w:
                        if o["name"] == s and avalevall == False:
                            avalevall = True
                            print("delet hoise",s)
                        else:
                            now.append(o)
                    with open ("expenses_2025-06-09.json","w")as f:
                        json.dump(hisab,f)
                    if avalevall == False:
                        print("This Name is not avalebll")
                except:
                    print("sorry, This file is not avalebll")  

            elif choice == "5":
                try:
                    with open ("expenses_2025-06-09.json","r")as f:
                        w = json.load(f)
                    with open ("expenses_2025-06-09.csv","w", newline="")as f2:
                        q = csv.writer(f2)
                        q.writerow(["Category","Name","Dam"])
                        for one in w:
                           q.writerow([one["category"], one["name"], one["dam"]])
                    with open ("expenses_2025-06-09.csv","r")as f:
                        r = f.read()
                        print(r)
                except:
                    print("This file is not avelavoll")

            elif choice == "6":
                print("Thank You!")
                break

            else:
                print("This namber is not hear")
w = P_E_T()