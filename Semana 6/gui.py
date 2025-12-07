import tkinter as tk
from tkinter import Frame, Label, Button
from number_entry import IntEntry  
import random

def main():

    #root sirve para crear la ventana
    root = tk.Tk()

    #juntamos lo objectivos de root y frame 
    frm_main=Frame(root)

    #sirve para darle el "nombre a la app"
    frm_main.master.title("number entry")

    #creo que sirve para dar los parametros a la ventana de la app
    #estaba en lo correcto
    frm_main.pack(padx=3, pady=3, fill=tk.BOTH, expand=True)
    
    #Estás llamando a la función setup_main y le estás enviando como argumento el frame frm_main.
    setup_main(frm_main)

    #sirve para que la aplicacion funcione
    #Es el bucle principal de Tkinter.
    frm_main.mainloop()

# Lanza varios dados
# Cada dado puede tener la cantidad de lados que tú decidas
# Suma todos los resultados
# Devuelve un texto con cada tiro y el total
def roll_dice(sides, count):

    sum=0
    roll_text=""

    for _ in range(count):
        die_roll=random.randint(1, sides)
        sum+=die_roll
        roll_text+= f"{die_roll} "
    roll_text+=f" Total {sum}"
    return roll_text

#Estás creando una función que se ejecutará cuando ocurra una acción (normalmente cuando apretes un botón).
#Dentro de la función estás cambiando el texto del label lbl_roll.
def make_roll_action(ent_sides, ent_count, lbl_roll):
    def roll_action():
        try:
            side=ent_sides.get()

        except ValueError:
                lbl_roll.config(text="deberias poner un numero valido")

        try:
            count=ent_count.get()
        except ValueError:
            lbl_roll.config(text="deberias poner un numero valido")
        
        
        roll_text=roll_dice(side, count)
        lbl_roll.config(text=f"{roll_text}")
    return roll_action
#Esta función configura el contenido del frame que me den.”
def setup_main( frm):

    #crea el texto en la aplicacion
    #Recibe un frame.
    #Crea un label dentro de ese frame.
    #Pero aún falta empacarlo para que se vea
    #tiene que it acompañado de un grid 
    lbl_sides=Label(frm, text="enter the number 2-20")

    #acomoda y da la posición al texto
    lbl_sides.grid(row=0, column=0)


    #Crear una caja de texto donde el usuario solo puede escribir números enteros.
    #frm → la entrada estará dentro del frame que le envíes.
    #lower_bound=2 → el número mínimo permitido es 2.
    #upper_bound=20 → el número máximo permitido es 20
    ent_sides=IntEntry(frm,width=4,lower_bound=2,upper_bound=20)
    ent_sides.grid(row=0, column=1)

    lbl_count=Label(frm, text="enter the number of dice to roll 1-10")
    lbl_count.grid(row=1, column=0)

    ent_count=IntEntry(frm,width=4,lower_bound=1,upper_bound=10)
    ent_count.grid(row=1, column=1)

    btn_roll=Button(frm, text="roll")
    btn_roll.grid(row=2, column=0, columnspan=2, sticky="w")
    lbl_roll=Label(frm,text="")
    lbl_roll.grid(row=3, column=0, columnspan=2)

    # Crea la función de acción, pasándole los widgets que necesita modificar.
    roll_action = make_roll_action(ent_sides, ent_count, lbl_roll)
    # Asigna la acción al botón. Esto se hace solo una vez.
    btn_roll.config(command=roll_action)


    









if __name__ == "__main__":
    main()    