#CramersRule.py


"""This program gets a 3 by 3 matrix from the user and then finds the determinant."""


def det3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return det



#main program begins
print("This program uses Cramer's Rule to solve a linear system.\nEnter each of 3 linear equations as four integers separated by space.\nFor example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.\n")


a, b, c, b1 = input("Enter equation 1: ").split()
d, e, f, b2 = input("Enter equation 2: ").split()
g, h, i, b3 = input("Enter equation 3: ").split()


a = float(a)
b = float(b)
c = float(c)
d = float(d)
e = float(e)
f = float(f)
g = float(g)
h = float(h)
i = float(i)
b1 = float(b1)
b2 = float(b2)
b3 = float(b3)

matrix1 = [[a, b, c],
           [d, e, f],
           [g, h, i]]

det_a = det3(matrix1)

if det_a == 0:
    print("The system does not have a unique solution because the determinant is 0.")

else: 
    matrixb1 = [[b1, b, c],
                [b2, e, f],
                [b3, h, i]]
    
    matrixb2 = [[a, b1, c],
                [d, b2, f],
                [g, b3, i]]
    
    matrixb3 = [[a, b, b1],
                [d, e, b2],
                [g, h, b3]]
    
x = det3(matrixb1) / det_a
y = det3(matrixb2) / det_a
z = det3(matrixb3) / det_a

print(f"\nThe system has a unique solution ({x}, {y}, {z})")