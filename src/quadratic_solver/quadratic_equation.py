class QuadraticEquation:
    def __init__(self, a, b,c ):
        self.a = a
        self.b = b
        self.c = c

    def calculate_discriminant(self):
        return self.b ** 2 - 4 * self.a * self.c
    
    def solve(self):
        if self.a == 0:
            raise ValueError("Coefficient 'a' cannot be zero.")
        
        discriminant = self.calculate_discriminant()
        
        if discriminant < 0:
            raise ValueError("The equation has no real solutions.")
        
        x1 = (-self.b + discriminant ** 0.5) / (2 * self.a)
        x2 = (-self.b - discriminant ** 0.5) / (2 * self.a)
        
        return x1, x2