from names import make_full_name, extract_family_name, extract_given_name
#importar el pytest para poder probar el codigo
import pytest

#definimos la funcion y hacemos la pruebita 
def test_make_full_name():
    #salia error por el espacio entre los nombres y ;
    #luego de correguir esta parte ya esta bien 
    #este si
    assert make_full_name("Sally", "Brown") == "Brown;Sally"
    assert make_full_name("John", "Smith") == "Smith;John"
    assert make_full_name("Sally", "Brown-Smith") == "Brown-Smith;Sally"

def test_extract_family_name():
    assert extract_family_name("Brown;Sally") == "Brown"
    assert extract_family_name("Smith;John") == "Smith"
    assert extract_family_name("Brown-Smith;Sally") == "Brown-Smith"

def test_extract_given_name():
    assert extract_given_name("Brown;Sally") == "Sally"
    assert extract_given_name("Smith;John") == "John"
    assert extract_given_name("Brown-Smith;Sally") == "Sally"






#resto del codigo de pytest para poder realizar las pruebas 
pytest.main(["-v", "--tb=line", "-rN", __file__])