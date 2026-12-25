#In The Name Of God
#Project Name:Small Store
#Programer:AmirHossein Ahmadi 
TAX_PERCENT = 10 
#توابع

Subtotal = 0
Item_Count = 0

#عنوان برنامه 

print("=" * 40)
print("    Small Shop Cash Register - V1")
print("=" * 40)

#تعریف منو

while True:
        print("</>")
        print("1) Add Item")
        print("2) Show Current Total")
        print("3) Print Invoice And Finish")
        print("4) Exit Without Invoice")
        Choice = input("Choice:  ").strip()
        
#بررسی انتخاب کاربر    

        match Choice:
            case "1" :
                Name = input("Item Name:  ").strip() 
                
                
                while True:
                    Text = input("Unit price (Toman): ").strip() # NEW
                    if Text.isdecimal() and int(Text) > 0:
                        Price = int(Text)
                        break
                    print("Pleace enter a positive  whole number. ")
                    
                    while True:
                        Text = input("Quantity: ").strip()
                        if Text.isdecimal() and int(Text) > 0:
                            Qty= int(Text)
                            break
                        print("Pleace enter a positive  whole number. ")
                        
                    Line_Total =  Price* Qty
                    Subtotal += Line_Total
                    Item_Count += Qty
                    print(f"{Name}: {Qty} x {Price:,} = {Line_Total:,} Toman")    
                Price = int(input("Unit Price (Toman): ")) #NEW
                Qty = int(input("Quantity: ")) #NEW
                if Price <= 0 or Qty <= 0 : #NEW
                    print("Price And Quantity Must Be Positive.") #NEW
                else: #NEW
                    Line_Total = Price * Qty #NEW
                    Subtotal =+ Line_Total # NEW
                    Item_Count =+ Qty #NEW
                    print(f"{Name}: {Qty} x {Price:,} = {Line_Total:,} Toman") # NEW 
            case "2" :  
                print(f"Items: {Item_Count} Current total: {Subtotal:,} Toman") # CHANGED
            case "3" :
                if Item_Count == 0:   #NEW (the whole case 3)
                    print("No Item Yet. ")
                else:
                    if Subtotal >= 2_000_000:
                        Percent = 10
                    elif Subtotal >= 500_000:
                        Percent = 5
                    else:
                        Percent = 0
                        Discount = Subtotal * Percent // 100
                        After_Discount = Subtotal - Discount
                        Tax = After_Discount * TAX_PERCENT // 100
                        Total = After_Discount +Tax
                        
                        print("</>") 
                        print("=" * 40)
                        print("                                 INVOICE")
                        print("=" * 40)
                        print(f"{'item':<14}: {Item_Count:>12}")
                        print(f"{'Subtotal':<14} : {Subtotal:>12} Toman")
                        print(f"{'Discount':<14}: {Discount:>12,} Toman ({Percent}%)") 
                        print(f"{'Tax':<14}: {Tax:>12,} Toman ({TAX_PERCENT}%)")   
                        print("-" * 40)
                        print(f"{'Total to pay':<14}: {Total:>12,} Toman")
                break
            case "0" :
                print("Godbye!")
                break
            
            case _:
                print("Invalid Choice.")



#چاپ نهایی


