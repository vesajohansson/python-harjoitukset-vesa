#tietorakenteet

hedelmat={
    "kiivi":1.1,
    "papaja":2.5,
    "sitruuna":3
}
yhteensä = 0

while True:

    hedelma = input("kerro hetelmät (tyhjä lopettaa): ")

    if hedelma == "":
        break

    
    if hedelma in hedelmat:
        print(f"{hedelma} hinta on {hedelmat[hedelma]}")
        yhteensä = yhteensä + hedelmat[hedelma]

    else:
        print("hetelmää ei kuule löytynyt")
        vastaus = input("haluatko lisätä uuden hedelmän? kyllä,ei :")
        if vastaus == "kyllä":
            hinta = float(input("anna hedelmän hinta:"))
            hedelmat[hedelma]=hinta

print(f"yhteensä :{yhteensä}")
for hedelma in hedelmat:
    print(f"{hedelma}: {hedelmat[hedelma]}")





