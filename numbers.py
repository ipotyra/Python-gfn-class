'''
Docstring for numbers

Ganze Zahlen: int
Fließkomma Zahlen:  float

Literals:
            - Zahlensystem (Binary (0,1), Octal(0-7), Decimal(0-9), Hexadecimal(0-9,A-F))
            
            relevante Funktionen:
                    bin(), oct(), hex()
            Binary Literals werden mit 0b oder 0B eingeleitet
            Octal Literals werden mit 0o oder 0O eingeleitet
            Hexadecimal Literals werden mit 0x oder 0X eingeleiet

'''

x = 0b10000 + 0x10 + 0o20
print('x =', x)

s = '0o20' # 16
print(type(s)) # class str

y = int(s,8)
print('y =', y) # A. 16, B. 0o20 c. Error D.