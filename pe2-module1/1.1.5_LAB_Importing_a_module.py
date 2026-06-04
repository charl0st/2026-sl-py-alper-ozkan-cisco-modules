import math as M
def sin(var):
    if (2*var == pi):
        return 0.99999999
    else :
        return None

pi = 3.14

print("Local sin ={}".format(sin(pi/2)))

print("Sin which one is imported from module is={}".format(M.sin(M.pi)))



