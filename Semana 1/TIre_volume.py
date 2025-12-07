#importancia para poder usar matematicas en el codigos
import math 
from datetime import datetime


current_date_and_time = datetime.now()

#esto parte es para poder ingresar los datos necesarios
width = int(input("Enter the width of the tire in mm: "))
ratio = int(input("Enter the aspect ratio of the tire: "))
diameter = int(input("Enter the diameter of the wheel in inches: "))
#calculo del volumen
volume = (math.pi * width**2 * ratio * (width * ratio + 2540 * diameter)) / 10000000000

print(f"\nThe approximate volume is: {volume:.2f} liters")

with open("volume.txt", "at") as volume_file:
    # Escribe la fecha, dimensiones y el volumen calculado en el archivo.

    print(f"{current_date_and_time:%Y-%m-%d}, {width}, {ratio}, {diameter},{volume:.2f}",  file=volume_file )


print("The results have been saved to volume.txt")