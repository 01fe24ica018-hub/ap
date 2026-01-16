from calculator import calculate

def test_calculate_operations():
    result = calculate(10, 5)
    
    assert result["add"] == 15
    assert result["sub"] == 5
    assert result["mul"] == 50
    assert result["div"] == 2