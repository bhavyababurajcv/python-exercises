def circle_calc(radius):
    area = 3.14159 * radius ** 2
    circumference = 2 * 3.14159 * radius
    diameter = 2 * radius
    return area, circumference, diameter

radius = int(input("Enter the radius of the circle: "))
area, circumference, diameter = circle_calc(radius)
print(f"Area: {area}")
print(f"Circumference: {circumference}")
print(f"Diameter: {diameter}")