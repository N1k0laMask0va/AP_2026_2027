import random
import json

class Vojak:
    def __init__(self, jmeno: str, hodnost: str, zdravi:int = 100, energie:int = 100):
        self.jmeno = jmeno
        self.hodnost = hodnost
        self.zdravi = zdravi
        self.energie = energie

    def __str__(self):
        return f"{self.hodnost} {self.jmeno} (Zdravi: {self.zdravi}%, Energie: {self.energie})!"
    
    def trenuj(self):
        vydej = random.randint(15,30)
        if self.energie >= vydej:
            self.energie -= vydej
            return f"{self.hodnost} {self.jmeno} absolvoval trénink a ztratil {vydej}% energie."
        else:
            return f"{self.hodnost} {self.jmeno} nemohl absolvovat trénink kvůli nedostatku energie!"
        
    def bitva(self):
        zraneni = random.randint(10,70)
        self.zdravi -= zraneni
        if self.zdravi < 0:
            self.zdravi = 0
        return f"{self.hodnost} {self.jmeno} v bitvě utržil zranění {zraneni}%. (Zbývá {self.zdravi}% zdraví.)"
    
    def toDict(self):
        return {
            "jmeno": self.jmeno,
            "hodnost": self.hodnost,
            "zdravi": self.zdravi,
            "energie": self.energie
        }
    
class Armada:
    def __init__(self, nazev: str):
        self.nazev = nazev
        self.vojaci = []
    
    def nabervojaka(self,vojak: Vojak):
        self.vojaci.append(vojak)
        print(f"Zařazen do jednotky: {vojak.hodnost} {vojak.jmeno}")
    
    def vypisarmadu(self):
        if len(self.vojaci) == 0:
            print(f"Jednotka {self.nazev} je prázdná.")
        else:
            print(f"---Sestava jednotky {self.nazev}---")
            for v in self.vojaci:
                print("-->", v)

    def odstranpadle(self):
        prezivsi = []
        for v in self.vojaci:
            if v.zdravi > 0:
                prezivsi.append(v)
            else:
                print(f"Padl v boji: {v.hodnost} {v.jmeno}.")
        self.vojaci = prezivsi
    
    def hromadnaakce(self):
        if len(self.vojaci) == 0:
            print("Nemáme žádné vojáky pro bitvu!")
            return
        print(f"jednotka {self.nazev} vyráží do boje!")
        for v in self.vojaci:
            print(v.bitva())
            self.odstranpadle()

    def ulozDoSouboru(self, nazevSouboru = "armada.json"):
        datakulozeni = []
        for v in self.vojaci:
            datakulozeni.append(v.toDict())

            #stary styl reseni -->
            #soubor = open("armada.json","w")
            #json.dump(datakulozeni, soubor)
            #soubor.close()
            
            with open(nazevSouboru, mode="w", encoding="utf-8") as soubor:
                json.dump(datakulozeni, soubor, ensure_ascii=False, indent=3)
            print(f"Úspěšně uloženo do souboru {nazevSouboru}!")

    def nacistZeSouboru(self, nazevSouboru = "armada.json"):
        try:
            with open(nazevSouboru, mode="r", encoding="utf-8") as soubor:
                nactenaData = json.load(soubor)
                self.vojaci = []

                for datavojaka in nactenaData:
                    novyVojak = Vojak(
                        jmeno=datavojaka["jmeno"],
                        hodnost=datavojaka["hodnost"],
                        zdravi=datavojaka["zdravi"],
                        energie=datavojaka["energie"]
                    )
                    self.vojaci.append(novyVojak)
            print(f"Úspěšně načtená data ze souboru {nazevSouboru}!")
            print(f"Načteno {len(self.vojaci)} vojáků!")
            pass
        except FileNotFoundError:
            print(f"Chyba! Soubor {nazevSouboru} nenalezen! Zkáza světa už přichází!")

#vojin = Vojak("Vojín z rodokmenu Tučních", "vojín", 10, 100)

#print(vojin)
#print(vojin.trenuj())
#print(vojin.bitva())
#armada.vypisarmadu()
#armada.nabervojaka(vojin)
#armada.vypisarmadu()
#armada.odstranpadle()
#armada.vypisarmadu()

armada = Armada("Armáda Madagaskarská")

while True:
    print("---"*30)
    print("--- HLAVNÍ MENU VELITELE ---")
    print("---"*30)
    print("1. Nabrat vojáky")
    print("2. Výpis armády")
    print("3. Trénink vojáků")
    print("4. Hromadná bitva")
    print("5. Konec programu")
    print("6. Ulož hru")
    print("7. Načti ze souboru")
    
    volba = input("Zadej číslo akce (1-7): ")

    match volba:
        case "1":
            jmeno = input("Zadej jméno vojáka: ")
            armada.nabervojaka(Vojak(jmeno,"vojín"))
        case "2":
            armada.vypisarmadu()
        case "3":
            if len(armada.vojaci) == 0:
                print("Jednotka je prrázdná, nikdo netrénuje.")
            else:
                print("Hromadný trénink")
                for v in armada.vojaci:
                    print(v.trenuj())
        case "4":
            armada.hromadnaakce()
        case "5":
            print("Velitel opouští základnu. Hra ukončena.")
            break
        case "6":
            armada.ulozDoSouboru()
        case "7":
            armada.nacistZeSouboru()
        case _:
            print("Neplatná volba. Zkus to znovu.")