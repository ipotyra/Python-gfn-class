
def calcBMI(w, h):
    bmi = w /(h/100) **2
    return bmi

# Funktion aufrufen



index =calcBMI(75.0, 185)               # 1: Positional arguments

index = calcBMI(w=75.0, h=185)          # 2. keyword arguments
index = calcBMI(h=185, w=75.0)

index = calcBMI(75.0, h=185)

print('index =', index)


def calcBMI(w, h, /):       # w und h können nur positional übergeben werden (positional-only parameters)
    bmi = w /(h / 100) ** 2
    return bmi


    
index =calcBMI(75.0, 185)               # 1: Positional arguments

# index = calcBMI(w=75.0, h=185)          # 2. Error
# index = calcBMI(h=185, w=75.0)

#index = calcBMI(75.0, h=185)

print('index =', index)

def calcBMI(*,w, h):            # keyword-only arguments: *,....
    bmi = w / (h /100) ** 2
    return bmi

# index = calcBMI(75.0, 185)
indec = calcBMI(w=75.0, h=185)
# index = calcBMI(75.0, h=185)
print('index =', index)

def f(a, b,/, *,c,d,e): # a, b -> Positional-only, d, d,e -> keyword only
    print('a =', a, 'b =', b, 'c =', c, 'd =', d, 'e= ', e)
    
    
f(1,2,d=3,c=4,e=5)

def berechneNetto(brutto, mwst=19): # mwst ist eine optionale Parameter
    netto = brutto + mwst / 100 * brutto
    return netto


total = berechneNetto(1000.0, 18.0)
print('total =', total)

total = berechneNetto(1000.0)
print('total =', total)

def g(a, b = 1, c= 2): # optional Parameter immer von rechts nach links!
    pass


print('total = ', total, 'index =', index, 'a =', 65, 'b =', 66) # N = 8
print('total = ', total, 'index =', index, 'a =', 65) # N = 6
print('total = ', total, 'index =', index) # N = 4
print('total = ', total) # N = 2
print() # N = 0

def fun(*v, p=1, q=2):
    print(len(v), p, q)
    
fun()   # fun(tuple(), p = 1, q = 2)
fun(5)  # v =(5,) , p =1, q = 2
# v = (1,2,3), p = 4 und q = 6
fun(1,2,3, p = 4,q= 6)