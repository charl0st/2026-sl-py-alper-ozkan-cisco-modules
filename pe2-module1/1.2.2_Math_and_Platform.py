import math as M
import platform as P

print("Check to math module what inside in it:")
print(dir(M))
print('\n',dir(P),'\n')

print("Calculate a hypotenuse this triangle (4,4):", M.hypot(4,4),'\n')
print("Operating System is ",P.system(),'\n')
print("Python implementatin is ", P.python_implementation(),'\n')
print("Python versin is ", P.python_version(),'\n')

