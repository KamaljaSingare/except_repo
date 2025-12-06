username=input("Enter your username")
pin=int(input("Enter your pin:"))
product={"TV":0,"Apple":0,"Oneplus":0,"Samsung":0,"Mobile":1,"Computer":0,"Refrigerater":0}
if ((username=="Raj" and pin==1234) or (username=="Ravi" and pin==1235) or (username=="Amar" and pin==1236)):
    print("welcome to flipkart")
    for i in range(1,7):
        print("select your product:1.TV 2.Mobile 3.Computer 4.Refrigerator 5.Billing 6.Quit")
        choice=int(input("Enter your choice:"))
        if choice==1:
            print("your choice is TV")
            qty=int(input("Enter your qty:"))
            cartopt=input("Do you want to add to cart Y/N:")
            if cartopt=="Y":
                product["TV"]=qty
                print("product is added to cart")
                print(Product)
            elif cartopt=="N":
                qty=int(input("Enter your qty:")
                product["TV"]=qty
                print("product is added to cart")
                print(product)
        if choice==2:
            print("your choice is Mobile")
                qty=int(input("Enter your qty:"))
                cartopt=input("Do you want to add to cart Y/N:")
                if cartopt == "Y":
                product["Mobile"] = qty
                print("product is add to cart")
                print(product)
        if choice == 3:
            print("your choice is Computer")
            qty = int(input("Enter your qty:"))
            cartopt = input("Do you want to add to cart Y/N:")
            if cartopt == "Y":
                product["Computer"]=qty
                print("product is add to cart")
                print(product)
        if choice == 4:
            print("your choice is Refrigerater")
            qty = int(input("Enter your qty:"))
            cartopt = input("Do you want to add to cart Y/N:")
            if cartopt == "Y":
                product["Refrigerater"] = qty
                print("product is add to cart")
                print(
                                                                                                                                               product)
                                                                                                                                           if choice == 5:
                                                                                                                                               print(
                                                                                                                                                   "your choice is billing")
                                                                                                                                           sum = (
                                                                                                                                                             product[
                                                                                                                                                                 "TV"] * 10000) + (
                                                                                                                                                             product[
                                                                                                                                                                 "Mobile"] * 5000) + (
                                                                                                                                                             product[
                                                                                                                                                                 "Computer"] * 25000) + (
                                                                                                                                                             product[
                                                                                                                                                                 "Refrigerater"] * 30000)
                                                                                                                                           if sum >= 50000:
                                                                                                                                               sum_final = sum * (
                                                                                                                                                           5 / 100)
                                                                                                                                           print(
                                                                                                                                               "your total amount with 5% discount is:",
                                                                                                                                               sum_final)
                                                                                                                                           else:
                                                                                                                                           print(
                                                                                                                                               "your total amount is:",
                                                                                                                                               sum)
                                                                                                                                           else:
                                                                                                                                           print(
                                                                                                                                               "Exit")

                                                                                                                                           if choice==2:
                                                                                                                          print("your choice is Mobile")
                                                                                                                          qty=int(input("Enter your qty:"))
                                                                                                                          cartopt=input("Do you want to add to cart Y/N:")
                                                                                                                          if cartopt=="Y":
                                                                                                                                          product["Mobile"]=qty
                                                                                                                                          print("product is add to cart")
                                                                                                                                          print(product)
                                                                                                             if choice==3:
                                                                                                                          print("your choice is Computer")
                                                                                                                          qty=int(input("Enter your qty:"))
                                                                                                                          cartopt=input("Do you want to add to cart Y/N:")
                                                                                                                          if cartopt=="Y":
                                                                                                                                          product["Computer"]=qty
                                                                                                                                          print("product is add to cart")
                                                                                                                                          print(product)
                                                                                                             if choice==4:
                                                                                                                          print("your choice is Refrigerater")
                                                                                                                          qty=int(input("Enter your qty:"))
                                                                                                                          cartopt=input("Do you want to add to cart Y/N:")
                                                                                                                          if cartopt=="Y":
                                                                                                                                          product["Refrigerater"]=qty
                                                                                                                                          print("product is add to cart")
                                                                                                                                          print(product)
                                                                                                             if choice==5:
                                                                                                                          print("your choice is billing")
                                                                                                                          sum=(product["TV"]*10000)+(product["Mobile"]*5000)+(product["Computer"]*25000)+(product["Refrigerater"]*30000)
                                                                                                                          if sum>=50000:
                                                                                                                                        sum_final=sum*(5/100)
                                                                                                                                        print("your total amount with 5% discount is:",sum_final)
                                                                                                                          else:
                                                                                                                               print("your total amount is:",sum)
                                                                                                             else:
                                                                                                                  print("Exit")




