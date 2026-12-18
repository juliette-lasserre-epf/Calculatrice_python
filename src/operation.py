def add (a, b):
    return a + b
def sous (a, b):
    return a-b
def mult (a, b):
    return a*b
def div(a, b):
    if b ==0:
        raise ValueError("Erreur, division par zero impossible")
    return a/b

