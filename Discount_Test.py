#In The Name Of God
#Project Name:Discount Calculation
#Programer:AmirHossein Ahmadi 

#تعریف تابع

Subtotal = int (input("Subtotal (Toman): "))

#تعریف شرط ها
if Subtotal >= 2_000_000 :
    Percent  =  10
elif Subtotal >= 500_000:
    Percent = 5
else:
    Percent = 0
    
#چاپ نهایی 

print(f"Discount: {Percent} % ")          