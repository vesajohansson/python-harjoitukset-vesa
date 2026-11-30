def laske_kustannus(kappaleh,määrä):
    kokonaisk = määrä * kappaleh
    return kokonaisk

#pääohjelma
vk = float(input("anna tuotteen valmistuskustannus euroina :"))
vm = int(input("montako tuotetta valmistetaan ? :"))
tulos = laske_kustannus(vk,vm)
print(f"valmistuksen kokonaiskustannus on : {tulos:.2f}")

