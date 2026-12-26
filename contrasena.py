import secrets
import string

letras = string.ascii_letters
numeros = string.digits
simbolos = string.punctuation
caracteres = letras + numeros + simbolos

LARGO = int(input("How many characters? "))

while LARGO < 12:
    print("Too short, at least 12.")
    LARGO = int(input("How many characters? "))

contrasena = ""

for i in range(LARGO):
    letra = secrets.choice(caracteres)
    contrasena = contrasena + letra

print("Your password:", contrasena)