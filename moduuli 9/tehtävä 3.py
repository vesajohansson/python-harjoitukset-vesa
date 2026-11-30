def analysoi_tuotanto(luvut):
    summa = 0
    suurin = 0
    for luku in luvut:
        summa = summa + luku
        if luku > suurin:
            suurin =luku
    return summa, suurin


tuotanto = [120, 150, 90, 180, 160]
kokonaism, suurin = analysoi_tuotanto(tuotanto)
print(f"tuotannon kokonaismäärä on {kokonaism}")
print(f"keskimääräinen päivätuotanto on {kokonaism / len (tuotanto)}")
print(f"suurin tuotanto on {suurin}")
