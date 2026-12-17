"""
Programmet skriver ut en hälsning till Jack Black
"""
# Programmet skriver ut en hälsning till Jack Black
year = 2026 # Hårdkodat värde för vilket år det är
name = input("Vad heter du?")
age = input("Skriv hur gammal du är")
year_born = str(year - int(age)) # Födelseår räknas ut (2025 - age)
greeting = "Hej " + name + ", du är " + age + " år gammal och föddes" + year_born
print(greeting)