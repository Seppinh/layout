"""
Author: Giuseppe Chavez Figari

Purpose:

"""

#importancion para que el programa sepa en que dias estamos y pueda seguir con los requerimientos necesarios
from datetime import datetime
Tues = 1
wed = 2
discount_rate = 0.10
sales_tax_rate = 0.06

subtotal = 0 

print("enter the quantity and price for each items:")
quantity = 99
while quantity !=0:
    quantity = (input("enter the quantity: "))
    if quantity !=0:
        price = float(input("enter the price: "))
        subtotal = subtotal + (quantity * price)
    
    
    
     



#esto parte nos ayuda hace posible saber que dia estamos para que pueda funcionar el siguiente codigo
#(es lo que creo, lo probrare un día martes y miercoles )
current_date_and_time = datetime.now()
weekday = current_date_and_time.weekday()

#este weekday sirve para definir un dia en especifico cuando no sea martes o miercoles
weekday = wed


#si el weekday de arriba no esta definido en los dos dias mencionados no se agrega el discount amount 
if weekday == Tues or weekday == wed:
    if subtotal >= 50:
        discount = subtotal * discount_rate
        subtotal = subtotal - discount
        print(f"Discount Amount: {discount: .2f}")
    else:
            difference = 50 - subtotal
            print(f" purchase ${difference: .2f} more to obtain a discount")
else:
    print("come back on Tuesday or Wednesday for a 10% Discount ")
    



#esta parte sirve para porder agregar los intereses segun lo que pide el programa 
sales_tax = subtotal * sales_tax_rate
print(f"Sales Tax: {sales_tax: .2f}")

#aca ya es para sacar la suma final de el discount con los taxes para dar la suma final 
total = subtotal + sales_tax
print(f"Total due: {total: .2f}")










