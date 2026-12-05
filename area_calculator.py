import math

def area_triangle(base, height):
    return 0.5 * base * height

def area_square(side):
    return side ** 2

def area_rectangle(length, width):
    return length * width

def area_circle(radius):
    return math.pi * (radius ** 2)

if __name__ == "__main__":
    print("=== Geometric Area Calculator ===")
    print("1. Triangle\n2. Square\n3. Rectangle\n4. Circle")
    choice = input("Choose a shape (1-4): ")

    if choice == "1":
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print(f"Area of Triangle: {area_triangle(b, h):.2f}")
    elif choice == "2":
        s = float(input("Enter side length: "))
        print(f"Area of Square: {area_square(s):.2f}")
    elif choice == "3":
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        print(f"Area of Rectangle: {area_rectangle(l, w):.2f}")
    elif choice == "4":
        r = float(input("Enter radius: "))
        print(f"Area of Circle: {area_circle(r):.2f}")
    else:
        print("Invalid choice.")
