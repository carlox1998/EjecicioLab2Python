from lab2.altavoz import Altavoz
import pytest

def test_creacion_altavoz_nombre():
    altavoz = Altavoz("Salón", 30)
    assert altavoz.nombre != "" and (0 <= altavoz.volumen <= 100)
    
def test_nombre_salon():
    altavoz = Altavoz("Salón", 30)  
    assert altavoz.nombre == "Salón"

def test_volumen():
    altavoz = Altavoz("Salón", 30)  
    assert altavoz.volumen != "" 
    
def test_estado():
    altavoz = Altavoz("Salón", 30)  
    assert altavoz.encendido == "Apagado"
    
def test_volumen_50():
    altavoz = Altavoz("Salón", 30)
    altavoz.volumen = 50 
    assert altavoz.volumen == 50
    
def test_volumen_0():
    altavoz = Altavoz("Salón", 30)  
    altavoz.volumen = 0 
    assert altavoz.volumen == 0

def test_volumen_100():
    altavoz = Altavoz("Salón", 30)  
    altavoz.volumen = 100 
    assert altavoz.volumen == 100

def test_volumen_superior_100():
    altavoz = Altavoz("Salón", 30)  
    altavoz.volumen = 101 
    assert altavoz.volumen == 100

def test_volumen_negativo():
    altavoz = Altavoz("Salón", 30)  
    altavoz.volumen = -1 
    assert altavoz.volumen == 0
    
def test_encender():
    altavoz = Altavoz("Salón", 30)  
    altavoz.encender()
    assert altavoz.encendido == "Encendido"

def test_apagar():
    altavoz = Altavoz("Salón", 30)
    altavoz.encender()
    altavoz.apagar()
    assert altavoz.encendido == "Apagado"
    
def test_almacena_cocina():
    altavoz = Altavoz("    Cocina     ", 30)
    assert altavoz.nombre == "Cocina"
    
#Pruebas de Validacion de Errores
def test_nombre_vacio_no_es_valido():
    with pytest.raises(ValueError):
        Altavoz("", 30)