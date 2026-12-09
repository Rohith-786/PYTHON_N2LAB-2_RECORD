import math

b = int(input("Enter base of the triangle: "))
h = int(input("Enter height of the triangle: "))
a = int(input("Enter side of the triangle: "))

print("1.Equilateral triangle\t 2.Isosceles triangle\t 3.Right-angle triangle")
choice = int(input("Enter the choice: "))

match choice:
    case 1:
        # Equilateral triangle
        area = (math.sqrt(3) / 4) * (a ** 2)
        print(f"Area of the equilateral triangle: {area:.2f}")
    case 2:
        # Isosceles triangle
        area = (b / 4) * math.sqrt(4 * (a ** 2) - (b ** 2))
        print(f"Area of the isosceles triangle: {area:.2f}")
    case 3:
        # Right-angle triangle
        area = 0.5 * b * h
        print(f"Area of the right-angle triangle: {area:.2f}")
    case _:
        print("Invalid choice! Please enter 1, 2, or 3.")

