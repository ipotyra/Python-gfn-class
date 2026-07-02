'''
Docstring for zeichenkette

Datentyp:
            class str
            
            Literals werden mit ', ", oder triple quote abbgegrenzt
            
            In Python es gibt char, char ist dann ein str der Länge 1
            
            str ist ein Container bzw Collection (Sammlet chars)
            
            str ist immutable
            
            Escape Sequence:
                                - Für bestimmte Sonderzeichen
            
'''

print('a')
print('\t') # Tabulator
print('\n') # new Line bzw Zeilenumbruch
print('\'') # '
print('\\') # \
print(len('\"')) # 1
print(len('\'\"\\\t')) # 4

name = 'alemu'
n = name.capitalize() # Alemu
print('name=', name, 'n = ', n)

