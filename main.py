cust_details={}
Y=True

while(Y):
    total_investment=0
    total_current_market_value=0
    customername=input("Enter you name:")
    if customername in cust_details:
        print("Customer already exist!")
    else:
        cust_details[customername] = {}
        total_noofstock=int(input("Total no of Stocks:"))
        for j in range(total_noofstock):
            stock_name=input("Stock Name:")
            stock_quantity=int(input("Stock Quantity:"))
            stock_purchaseprice=float(input("Stock purchase price:"))
            stock_currentpricevalue=float(input("Stocks current market value:"))
            cust_details[customername][stock_name]={"Stock Quantity": stock_quantity,"Stock Purphase Price": stock_purchaseprice,"Stock Current Market value":stock_currentpricevalue}
        for stockname,stockdetails in cust_details[customername].items():
            stock_investment=stockdetails["Stock Quantity"]*stockdetails["Stock Purphase Price"]
            current_price=stockdetails["Stock Quantity"]*stockdetails["Stock Current Market value"]
            total_investment+=stock_investment
            total_current_market_value+=current_price
            print(f"Stock Name: {stockname}")
            print(f"Stock investment: {stock_investment}")
            print(f"Curent Stock Market value: {current_price}")
            pl=current_price-stock_investment
            if pl>0:
                print(f"Profit: {pl}")
            elif pl==0:
                print("Your investment is currently at break-even. No profit or loss.")
            else:
                print(f"Loss : {-pl}")

            if stock_investment>0:
                perc=(pl/stock_investment)*100
                print(f"Percentage: {perc:.2f}%")
        
            else:
                print("percentage cannot be calculated because the investment is zero.")
        print(f"Total Stock investment: {total_investment}")
        print(f"Total Curent Stock Market value: {total_current_market_value}")
        overPl=total_current_market_value-total_investment
        if overPl>0:
            print(f"Profit: {overPl}")
        elif overPl==0:
            print("Your investment is currently at break-even. No profit or loss.")
        else:
            print(f"Loss : {-overPl}")
        if total_investment>0:
            perc=(overPl/total_investment)*100
            print(f"Percentage: {perc:.2f}%")
        
        else:
            print("percentage cannot be calculated because the investment is zero.")
        repeat=input("Is another customer to be added(YES/NO):")
        if repeat.lower()=="yes":
            Y=True
        else:
            Y=False
    




