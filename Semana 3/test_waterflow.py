from waterflow import water_column_height, pressure_gain_from_water_height, pressure_loss_from_pipe, pressure_loss_from_pipe_reduction, pressure_loss_from_fittings, reynolds_number, pressure_loss_from_pipe_reduction
from pytest import approx
import pytest



"""
Author: Giuseppe Americo Chavez Figari
Purpose:

# en este codigo aprros funciona la expectiva de lo que nos piden
# y abs la tolerencia absoluta permitida para las formulas



"""





#aca esta bien por que son medidas del tanque donde va almacenada del agua 
#la formula esta en el waterflow
#puedes revisar si no recuerdas 
def test_water_column_height():
    wch = water_column_height(0.0, 0.0)
    assert wch == approx(0.0)

    wch = water_column_height(0.0, 10.0)
    assert wch == approx(7.5)

    wch = water_column_height(25.0, 0.0)
    assert wch == approx(25.0)

    wch = water_column_height(48.3, 12.8)
    assert wch == approx(57.9)

#aca necesitas poner el codigo de la siguiente de manera por que mides
#la aultura x densidad del agua x gravedad
def test_pressure_gain_from_water_height():
    # Prueba con altura 0, la presión debe ser 0.
    pg = pressure_gain_from_water_height(0.0)
    assert pg == approx(0.0)

    # Prueba con altura 30.2m, la presión debe ser aprox. 295.628 kPa.
    pg = pressure_gain_from_water_height(30.2)
    assert pg == approx(295.628, abs=0.001)

    pg = pressure_gain_from_water_height(50.0)
    assert pg == approx(489.450, abs=0.001)

#para esto necesitas 3 datos dentro de los () del def
#(friction_factor, pipe_length, fluid_velocity, pipe_diamete)
#friccion. largo del tubo y velocidad del agua
def test_pressure_loss_from_pipe(): 
    # Caso 1: Si la longitud de la tubería es 0, la pérdida de presión debe ser 0.
    loss = pressure_loss_from_pipe(0.048692	,0.00, 0.018, 1.75)
    assert loss == approx(0.000, abs=0.001)
    loss = pressure_loss_from_pipe(0.048692	,200.00, 0.000, 1.75)
    assert loss == approx(0.000, abs=0.001)
    loss = pressure_loss_from_pipe(0.048692	,200.00,0.018, 0.00)
    assert loss == approx(0.000, abs=0.001) # Si la velocidad es 0, la pérdida es 0.
    loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 1.75)
    assert loss == approx(-113.008, abs=0.001)


#en esta parte del codigo cambiamos un poco 
#por que habia un pequeño error de logica en el waterflow (fluid_velocity *2*quantity_fittings)
#ahora esta correcto
def test_pressure_loss_from_fittings():
    loss_fittings = pressure_loss_from_fittings(0.00, 3)
    assert loss_fittings == approx(0.000, abs=0.001)
    loss_fittings = pressure_loss_from_fittings(1.65, 0)
    assert loss_fittings == approx(0.000, abs=0.001)
    loss_fittings = pressure_loss_from_fittings(1.75, 2) # Con la fórmula corregida, el valor esperado es -0.122
    assert loss_fittings == approx(-0.122, abs=0.001)
    loss_fittings = pressure_loss_from_fittings(1.65, 2)
    assert loss_fittings == approx(-0.109, abs=0.001) # Con la fórmula corregida, el valor esperado es -0.109
    loss_fittings = pressure_loss_from_fittings(1.75, 5)
    assert loss_fittings == approx(-0.306, abs=0.001)


#aca agregamos el codigo faltante en waterflow
#en esta parte el codigo funcionaba pero tubimos que definir la viscosidad del agua
#por que, que funcione no significa que este bien
#al definir la viscosidad nos ahorramos errores y bugs
def test_reynolds_number():
    reynolds = reynolds_number(0.048, 0.00	)
    assert reynolds == approx(0, abs=1)
    reynolds = reynolds_number(0.048692, 1.65	)
    assert reynolds == approx(80069, abs=1)


#aca agregamos bien bonito y con practica de esto mejoraras
#sigue asi giuseppe confio en ti

def pressure_loss_from_pipe_reduction():
    pressure_loss = pressure_loss_from_pipe_reduction(0.28687, 0.00, 1, 0.048692)
    assert pressure_loss == approx(0.000, abs=0.001)
    pressure_loss = pressure_loss_from_pipe_reduction(0.28687, 1.65, 471729, 0.048692)
    assert pressure_loss == approx(-163.744, abs=0.001)
    pressure_loss = pressure_loss_from_pipe_reduction(0.28687, 1.75, 500318, 0.048692)
    assert pressure_loss == approx(-184.182, abs=0.001)



# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])