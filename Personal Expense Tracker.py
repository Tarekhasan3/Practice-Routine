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
                p = input("Enter Your prize name: ")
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
                    s = input("Enter delet Category name: ")
                    with open ("expenses_2025-06-09.json","r") as f:
                           w = json.load(f)
                    w = [one for one in w if one["category"] != s]
                    with open ("expenses_2025-06-09.json","w") as f:
                               json.dump(w,f)
                except:
                    print("sorry This category is not in This file")  

            elif choice == "5":
                try:
                    with open ("expenses_2025-06-09.json","r")as f:
                        w = json.load(f)
                    with open ("expenses_2025-06-09.csv","w")as f2:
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