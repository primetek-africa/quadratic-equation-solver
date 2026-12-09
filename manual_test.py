from quadratic_solver.quadratic_equation import QuadraticEquation

def run_manual_test():
    print("Stating manual test...\n")
    
    # Test 1: Two different real roots
    equation = QuadraticEquation(1, -5, 6)
    x1, x2 = equation.solve()
    
    print("Test 1: x^2 - 5x + 6 = 0")
    print("Expected: 2 and 3")
    print(f"Actual: {x1} and {x2}")
    print(f"Result: {'PASS' if (
        abs(x1 - 3) < 0.000001 and
        abs(x2 - 2) < 0.000001
    ) else 'FAIL'}\n")
    
    # Test 2: Repeated root
    equation = QuadraticEquation(1, -4, 4)
    x1, x2 = equation.solve()
    
    print("Test 2: x^2 - 4x + 4 = 0")
    print("Expected: 2 and 2")
    print(f"Actual: {x1} and {x2}")
    print(f"Result: {'PASS' if (
        abs(x1 - 2) < 0.000001 and
        abs(x2 - 2) < 0.000001
    ) else 'FAIL'}\n")
    
    # Test 3: Invalid quadratic equation
    print("Test 3: Coefficient a = 0")
    
    try:
        equation = QuadraticEquation(0, 2, 1)
        equation.solve()
        print("Result: FAIL")
    except ValueError:
        print("Result: Pass")
        
if __name__ == "__main__":
    run_manual_test()