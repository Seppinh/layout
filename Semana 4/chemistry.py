

def make_periodic_table():
    periodic_table_dict = {
        # symbol: [name, atomic_mass]
        "Ac": ["Actinium", 227],
        "Ag": ["Silver", 107.8682],
        "Al": ["Aluminum", 26.9815386],
        "Ar": ["Argon", 39.948],
        "As": ["Arsenic", 74.9216],
        "At": ["Astatine", 210],
        "Au": ["Gold", 196.966569],
        "B": ["Boron", 10.811],
        "Ba": ["Barium", 137.327],
        "Be": ["Beryllium", 9.012182],
        "Bi": ["Bismuth", 208.9804],
        "Br": ["Bromine", 79.904],
        "C": ["Carbon", 12.0107],
        "Ca": ["Calcium", 40.078],
        "Cd": ["Cadmium", 112.411],
        "Ce": ["Cerium", 140.116],
        "Cl": ["Chlorine", 35.453],
        "Co": ["Cobalt", 58.933195],
        "Cr": ["Chromium", 51.9961],
        "Cs": ["Cesium", 132.9054519],
        "Cu": ["Copper", 63.546],
        "Dy": ["Dysprosium", 162.5],
        "Er": ["Erbium", 167.259],
        "Eu": ["Europium", 151.964],
        "F": ["Fluorine", 18.9984032],
        "Fe": ["Iron", 55.845],
        "Fr": ["Francium", 223],
        "Ga": ["Gallium", 69.723],
        "Gd": ["Gadolinium", 157.25],
        "Ge": ["Germanium", 72.64],
        "H": ["Hydrogen", 1.00794],
        "He": ["Helium", 4.002602],
        "Hf": ["Hafnium", 178.49],
        "Hg": ["Mercury", 200.59],
        "Ho": ["Holmium", 164.93032],
        "I": ["Iodine", 126.90447],
        "In": ["Indium", 114.818],
        "Ir": ["Iridium", 192.217],
        "K": ["Potassium", 39.0983],
        "Kr": ["Krypton", 83.798],
        "La": ["Lanthanum", 138.90547],
        "Li": ["Lithium", 6.941],
        "Lu": ["Lutetium", 174.9668],
        "Mg": ["Magnesium", 24.305],
        "Mn": ["Manganese", 54.938045],
        "Mo": ["Molybdenum", 95.96],
        "N": ["Nitrogen", 14.0067],
        "Na": ["Sodium", 22.98976928],
        "Nb": ["Niobium", 92.90638],
        "Nd": ["Neodymium", 144.242],
        "Ne": ["Neon", 20.1797],
        "Ni": ["Nickel", 58.6934],
        "Np": ["Neptunium", 237],
        "O": ["Oxygen", 15.9994],
        "Os": ["Osmium", 190.23],
        "P": ["Phosphorus", 30.973762],
        "Pa": ["Protactinium", 231.03588],
        "Pb": ["Lead", 207.2],
        "Pd": ["Palladium", 106.42],
        "Pm": ["Promethium", 145],
        "Po": ["Polonium", 209],
        "Pr": ["Praseodymium", 140.90765],
        "Pt": ["Platinum", 195.084],
        "Pu": ["Plutonium", 244],
        "Ra": ["Radium", 226],
        "Rb": ["Rubidium", 85.4678],
        "Re": ["Rhenium", 186.207],
        "Rh": ["Rhodium", 102.9055],
        "Rn": ["Radon", 222],
        "Ru": ["Ruthenium", 101.07],
        "S": ["Sulfur", 32.065],
        "Sb": ["Antimony", 121.76],
        "Sc": ["Scandium", 44.955912],
        "Se": ["Selenium", 78.96],
        "Si": ["Silicon", 28.0855],
        "Sm": ["Samarium", 150.36],
        "Sn": ["Tin", 118.71],
        "Sr": ["Strontium", 87.62],
        "Ta": ["Tantalum", 180.94788],
        "Tb": ["Terbium", 158.92535],
        "Tc": ["Technetium", 98],
        "Te": ["Tellurium", 127.6],
        "Th": ["Thorium", 232.03806],
        "Ti": ["Titanium", 47.867],
        "Tl": ["Thallium", 204.3833],
        "Tm": ["Thulium", 168.93421],
        "U": ["Uranium", 238.02891],
        "V": ["Vanadium", 50.9415],
        "W": ["Tungsten", 183.84],
        "Xe": ["Xenon", 131.293],
        "Y": ["Yttrium", 88.90585],
        "Yb": ["Ytterbium", 173.054],
        "Zn": ["Zinc", 65.38],
        "Zr": ["Zirconium", 91.224],
        "Am": ["Americium", 243],
        "Bk": ["Berkelium", 247],
        "Cf": ["Californium", 251],
        "Cm": ["Curium", 247],
        "Es": ["Einsteinium", 252],
        "Fm": ["Fermium", 257],
        "Lr": ["Lawrencium", 262],
        "Md": ["Mendelevium", 258],
        "No": ["Nobelium", 259],
        "Rf": ["Rutherfordium", 267],
        "Db": ["Dubnium", 268],
        "Sg": ["Seaborgium", 271],
        "Bh": ["Bohrium", 272],
        "Hs": ["Hassium", 270],
        "Mt": ["Meitnerium", 276],
        "Ds": ["Darmstadtium", 281],
        "Rg": ["Roentgenium", 280],
        "Cn": ["Copernicium", 285],
        "Nh": ["Nihonium", 286],
        "Fl": ["Flerovium", 289],
        "Mc": ["Moscovium", 290],
        "Lv": ["Livermorium", 293],
        "Ts": ["Tennessine", 294],
        "Og": ["Oganesson", 294]
    }
    return periodic_table_dict


# Importa la función parse_formula desde el archivo formula.py
from formula import parse_formula

# These are the indexes of the
# elements in the periodic table.
NAME_INDEX = 0
ATOMIC_MASS_INDEX = 1

# These are the indexes of the parts of a chemical formula
# tuple that are returned by the parse_formula function.
SYMBOL_INDEX = 0
QUANTITY_INDEX = 1


def compute_molar_mass(symbol_quantity_list, periodic_table_dict):
    """Compute and return the total molar mass of all the
    elements listed in symbol_quantity_list.

    Loop through the items in the symbol_quantity_list.
    For each item in the list use the element's symbol to
    lookup the atomic mass of the element in the
    periodic_table_dict dictionary.
    Multiply the element's atomic weight by the quantity of atoms
    for the element (from the symbol_quantity_list) and add
    that to the total mass.

    Parameters
        symbol_quantity_list: a compound list returned from the
            parse_formula function. Each small list in
            symbol_quantity_list has this form: ["symbol", quantity].
        periodic_table_dict: the compound dictionary returned from
            make_periodic_table.
    Return: the total molar mass of all the elements in
        symbol_quantity_list.
    """
    total_molar_mass = 0.0
    for symbol, quantity in symbol_quantity_list:
        atomic_mass = periodic_table_dict[symbol][ATOMIC_MASS_INDEX]
        total_molar_mass += atomic_mass * quantity
    return total_molar_mass


def main():
    # Pide al usuario una fórmula química.
    formula = input("Enter the molecular formula of the sample: ")
    # Pide al usuario la masa de la muestra en gramos.
    mass_in_grams = float(input("Enter the mass in grams of the sample: "))

    # Llama a la función make_periodic_table y guarda el diccionario devuelto.
    periodic_table_dict = make_periodic_table()

    # Llama a parse_formula para obtener la lista de elementos en la fórmula.
    symbol_quantity_list = parse_formula(formula, periodic_table_dict)

    # Llama a compute_molar_mass para calcular la masa molar.
    molar_mass = compute_molar_mass(symbol_quantity_list, periodic_table_dict)

    # Muestra la masa molar.
    print(f"{molar_mass:.5f} grams/mole")

    # Calcula el número de moles en la muestra.
    number_of_moles = mass_in_grams / molar_mass

    # Muestra el número de moles.
    print(f"{number_of_moles:.5f} moles")

if __name__ == "__main__":
    main()