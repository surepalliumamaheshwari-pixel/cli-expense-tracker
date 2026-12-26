
expenses=[]
while True:
    print("1.Add\n2.view\n3.total\n4.highest expense\n5.exit")
    choice=int(input())
    match(choice):
        case 1:
            item={}
            for k in range(3):
                key=(input("Key(amt/category/note):").strip().lower())
                value=(input("value:").strip())
                if key in ('amt','amount'):
                    item[key]=float(value)
                else:
                    item[key]=value
            expenses.append(item)
        case 2:
            if not expenses:
                print("no expenses yet")
            else:
                print(expenses)
        case 3:
            if not expenses:
                print("no expenses yet")
            else:
                print("total expenses")
                total=0.0
                for e in expenses:
                    total+=e.get('amt',e.get('amount',0.0))
                print(total)
        case 4:
            if not expenses:
                print("no expenses yet")
            else:
                highest=max(expenses, key=lambda x: x.get('amt', x.get('amount', 0.0)))
                print("highest expense:", highest)
        case 5:
            print("exit")
            break
        case _:
            print("invalid choice,try again")



