oppilaat= {"viivi" :["python","matikka","kemia"],"ahmed" :["matikka","puutyö","python"],"pekka" :["matikka","myynti","fysiikka"]}

for nimi, kurssit in oppilaat.items():
    print(f"{nimi}: {kurssit}")

uusi_nimi=input("anna uuden oppilaan nimi:")
uudet_kurssit=[]

while True:
    kurssi = input("anna kurssi tyhjä lopettaa :")
    if kurssi == "":
        break
    uudet_kurssit.append(kurssi)
oppilaat[uusi_nimi]= uudet_kurssit

for nimi, kurssit in oppilaat.items():
    print(f"{nimi}: {kurssit}")
