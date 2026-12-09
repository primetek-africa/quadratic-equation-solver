import pytest

from quadratic_solver.quadratic_equation import QuadraticEquation

def test_two_different_real_roots():
    equation = QuadraticEquation(1, -5, 6)
    
    x1, x2 = equation.solve()
    
    assert x1 == pytest.approx(3)
    assert x2 == pytest.approx(2)
    
def test_repeated_root():
    equation = QuadraticEquation(1, -4, 4)
    
    x1, x2 = equation.solve()
    
    assert x1 == pytest.approx(2)
    assert x2 == pytest.approx(2)
    
def test_discriminant_calculation():
    equation = QuadraticEquation(1, -5, 6)
    
    assert equation.calculate_discriminant() == 1
    
def test_zero_coefficient_raises_exception():
    equation = QuadraticEquation(0, 2, 1)
    
    with pytest.raises(ValueError):
        equation.solve()
        
def test_negative_discriminant_raises_exception():
    equation = QuadraticEquation(1,0,1)
    
    with pytest.raises(ValueError):
        equation.solve()