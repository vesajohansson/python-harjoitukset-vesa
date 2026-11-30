def laske_voitto(valmistuskustannus,myyntihinta,myytyjen_määrä):
    voitto = (myyntihinta - valmistuskustannus) * myytyjen_määrä
    return voitto

vk = float(input(" anna tuotteen valmistuskustannus :"))
mh = float(input("anna tuotteen myyntihinta :"))
mm = int(input("kuinka monta tuotetta myytiin?:"))
tulos = laske_voitto(vk,mh,mm)

print(f"kokonaisvoitto on:{tulos:.1f}")

if tulos < 0:
    print("tuotanto on tappiollista")

else:
    print("tuotanto on kannattavaa")

