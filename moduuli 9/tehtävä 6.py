varasto = {
"Pöytä": 20,
"Tuoli": 50,
"Hylly": 15
}

for tuote, määrä in varasto.items():
    print(f"{tuote}: {määrä}")
uusi_tuote =input("anna uuden tuottenen nimi:")
uusi_määrä =int(input("anna tuotteen määrä:"))

if uusi_tuote in varasto:
    

