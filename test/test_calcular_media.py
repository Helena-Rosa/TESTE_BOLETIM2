from boletim.calculos import calcular_media
import pytest

@pytest.mark.parametrize("notas, resultados",
                         (
                             ([10,5,3],6.0),
                             ([5.5,6.3,8.2],6.7),
                             ([8], 8), 
                             ([1, 10, 8, 5.5, 3, 7, 6.7, 7.6, 3], 5.9),
                             ([0,0,0],0),
                             ([10, 10, 10], 10)
                         ),
                         ids=["3 notas inteiras",
                              "3 notas decimais",
                              "nota inteira e decimais",
                              "apenas 1 nota",
                              "varias notas",
                              "menor nota"
                              ])
def test_blotim_happy_patch(notas, resultados):
    assert calcular_media (notas) == resultados
