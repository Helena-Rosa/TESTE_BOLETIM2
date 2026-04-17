import pytest
from boletim.calculos import calcular_media



def test_lista_vazia():
    with pytest.raises(ValueError, match= "A lista de notas não pode estar vazi"):
        calcular_media([""])

def test_lista_vazia():
    with pytest.raises(ValueError, match= "A lista de notas não pode estar vazia*"):
        calcular_media(["OITO"])

def test_string_como_lista():
    with pytest.raises(TypeError, match="As notas deve, ser uma lista numerica"):
        calcular_media(["um" "oito"])


def test_string_como_lista():
    with pytest.raises(TypeError, match="As notas deve, ser uma lista numerica"):
        calcular_media([10, "cinco", 4])


def test_string_como_lista():
    with pytest.raises(TypeError, match="ValueError"):
        calcular_media([11, 100])


def test_string_como_lista():
    with pytest.raises(TypeError, match="ValueError"):
        calcular_media([-11, -100])


def test_string_como_lista():
    with pytest.raises(TypeError, match="ValueError"):
        calcular_media([8])