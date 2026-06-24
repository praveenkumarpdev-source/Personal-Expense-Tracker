age = 20
height = 6.1
x = 2 + 3j

#Area of a Triangle
print('Area of a Triangle');
base = int(input('Enter base in cms:'))
height = int(input('Enter height in cms:'))
print('Area of triangle is',0.5 * base * height)

#Perimeter of a Triangle
a = int(input('Enter side a in cms:'))
b = int(input('Enter side b in cms:'))
c = int(input('Enter side c in cms:'))
print('Perimeter of triangle is', a + b + c)

#Area of a Rectangle and perimeter

length = int(input('Enter Length in cms:'))
width = int(input('Enter Width in cms:'))
area = length * width
perimeter = 2 * (length + width)
print('Area of Rectangle is', area)
print('Perimeter of Rectangle is', perimeter)

#Area and circumference of a Circle

radius = float(input("Enter radius in cms: "))
pi = 3.14
area = pi * radius * radius
circumference = 2 * pi * radius
print("Area =", area)
print("Circumference =", circumference)

# slope, x-intercept and y-intercept of y = 2x -2
slope = 2
x_intercept = 1
y_intercept = -2
print("Slope =", slope)
print("x-intercept =", x_intercept)
print("y-intercept =", y_intercept)

x1, y1 = 2, 2
x2, y2 = 6, 10

slope = (y2 - y1) / (x2 - x1)
distance = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
print("Slope =", slope)
print("Distance =", distance)

#Compare slopes
print("Are slopes equal?", 2 == slope)

#Find x when y = x² + 6x + 9 becomes 0
for x in range(-10, 11):
    y = x**2 + 6*x + 9
    if y == 0:
        print("y becomes 0 when x =", x)

#Length comparison
print(len("python") != len("dragon"))
print('on' in 'python' and 'on' in 'dragon')

sentence = "I hope this course is not full of jargon."
print ('jargon' in sentence)

print('on' not in 'python' and 'on' not in 'dragon')

Length = len('python')
print(Length)
print(float(Length))
print(str(float(Length)))

num = int(input("Enter a number: "))
print(num % 2 == 0)

print(7 // 3 == int(2.7))

print(type('10') == type(10))

print(int(9.8) == 10)

hours = int(input('Enter hours:'))
rate = int(input('Enter rate per hour:'))
earnings = hours * rate
print('Your earnings:', earnings)

years = int(input('Enter number of years you have lived:'))
seconds = years * 365 * 24 * 60 * 60
print('You have lived for', seconds, 'seconds.')

print("1\t1\t1\t1\t1")
print("2\t1\t2\t4\t8")
print("3\t1\t3\t9\t27")
print("4\t1\t4\t16\t64")
print("5\t1\t5\t25\t125")