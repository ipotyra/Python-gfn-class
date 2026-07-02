# BMI Berechnen und Auswerten
# BMI = Körpergewicht : (Körpergröße)2, Körperhewicht in kg und Körpergröße in Meter
#TODO: Erstelle ein Programm, welches Körpergewicht in kg und Körpergröße in cm  aus der
# Tastatur einliest und den BMI berechnet.
# Das Programm soll den berechneten BMI auf der Konsole ausgeben.
# Das Programm soll auch den BMI auswerten und den Auswertungstext auf der Konsole ausgeben
#Beispiel: Körpergewicht in kg: 58, Körpergröße in cm: 173
# => BMI = 19.4 und Evaluation: Du hast Normalgewicht
# Auswertung:
#            Kritisches Untergewicht :  < 16
#            Untergewicht:              16 - 18,5
#            Normalgewicht:             18,5 - 25
#            Leichtes Übergewicht:      25 - 30
#            Übergewicht:               > 30

# Einlesen

weight = input('Bitte dein Gewicht in kkg: ')
height = input('Bitte deine Größe in cm: ')
print(weight, height)
# BMI = Körpergewicht : (Körpergröße inmeter)2
print(type(weight), type(height))
# Konvertierung: str -> float und str -> int

weight = float(weight)
height = int(height)

print(type(weight), type(height))

bmi = weight / (height/100)** 2
#Priorität: () -> ** -> (*, /, //, %) -> (+,-)
# 
print(weight, height)
print('BMI', bmi)

# Auswertung:
#            Kritisches Untergewicht :  < 16
#            Untergewicht:              16 - 18,5
#            Normalgewicht:             18,5 - 25
#            Leichtes Übergewicht:      25 - 30
#            Übergewicht:               > 30

evalText = ''
if bmi < 16:
    evalText = 'Kritisches Untergewicht'
elif bmi <= 18.5:
    evalText = 'Untergewicht'
elif  bmi <= 25:
    evalText = 'Normalgewicht'
elif bmi <= 30:
    evalText = 'Leichtes Übergewicht'
else:
    evalText = 'Übergewicht'

# Ausgabe: Du bist 59.5 kg schwer, 173 cm groß, hast den BMI = 19.4 und du hast Normalgewicht

# Rufe die Methode print entsprechend auf!

# f-string
print(f'Du bist {weight} kg schwer, {height} cm groß, hast den BMI = {bmi:.4f} und du hast {evalText}')

# Mittels der Methode format
print('Du bist {} kg schwer, {} cm groß, hast den BMI = {:.2f} und du hast {}'.format(weight, height, bmi, evalText))
# Mittels Konkatenation ( +)
bmi_formated = f'{bmi:.2f}'
print('Du bist ' + str(weight) + 'kg schwer, ' + str(height) + ' cm groß' + ', hast den BMI = ' + bmi_formated+ ' und hast ' + evalText  )

print('du bist', weight, ' kg schwer', ',', height, 'cm groß, hast den BMI =', bmi, 'und hast', evalText )
    
    

