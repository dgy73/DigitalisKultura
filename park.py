class Felajanlás:
    def __init__(self, sorszám:int, első:str, utolsó:str, szín:str):
        self._sorszám = sorszám
        self._első = int(első)
        self._utolsó = int(utolsó)
        self._szín = szín

    @property
    def sorszám(self):
        return self._sorszám

    
    @property
    def első(self):
        return self._első

    
    @property
    def utolsó(self):
        return self._utolsó

    
    @property
    def szín(self):
        return self._szín

    @property
    def mindkétoldal(self):
        return self.első > self.utolsó

class Ágyás:
    def __init__(self, sorszám:int):
        self._sorszám = sorszám
        self.felajánlások = []

    def újfelajanlás(self, felajanlás):
        self.felajánlások.append(felajanlás)

    @property
    def felajánlásokszáma(self):
        return len(self.felajánlások)

    @property
    def elsőfelajanlósorszáma(self):
        if self.felajánlásokszáma == 0:
            return None
        return self.felajánlások[0].sorszám

    @property
    def elsőszín(self):
        if self.felajánlásokszáma == 0:
            return None
        return self.felajánlások[0].szín

    @property
    def összesszín(self):
        if self.felajánlásokszáma == 0:
            return None
        L = []
        for f in self.felajánlások:
            if f.szín not in L:
                L.append(f.szín)
        return L

    def __str__(self):
        if self.felajánlásokszáma == 0:
            return "# 0"
        return f"{self.elsőszín} {self.elsőfelajanlósorszáma}"

class Park:
    def __init__(self, fájl):
        self.ágyások = {}
        self.felajánlások = []
        self.ágyásokszáma = None
        self.beolvas(fájl)

    def beolvas(self,fájl):
        with open(fájl, encoding="utf-8")as BE:
            self.ágyásokszáma = int(BE.readline())
            for i in range(1, self.ágyásokszáma +1):
                self.ágyások[i] = Ágyás(i)
            for i, sor in enumerate(BE,1):
                adat = sor.strip().split()
                f = Felajanlás(i, *adat)
                self.felajánlások.append(f)
                tartomány = set(range(f.első, self.ágyásokszáma + 1))| set(range(1, f.utolsó + 1)) if f.mindkétoldal else range(f.első, f.utolsó + 1)
                for j in tartomány:
                    self.ágyások[j].újfelajanlás(f)
                

    @property
    def felajánlásokszáma(self):
        return len(self.felajánlások)

    @property
    def mindkétoldalonültetők(self):
        return tuple(f.sorszám for f in self.felajánlások if f.mindkétoldal)

    @property
    def megoldás(self):
        if all(a.felajánlásokszáma > 0 for a in self.ágyások.values()):
            return "Minden ágyás beültetésére van jelentkező."
        if sum(a.felajánlásokszáma for a in self.ágyások.values())>= self.ágyásokszáma:
            return "Átszervezéssel megoldható a beültetés."
        return "A beültetés nem oldható meg."

    def színlista(self, fájl):
        with open(fájl, "w", encoding="utf-8")as KI:
            for a in self.ágyások.values():
                print(a, file=KI)
    

def main():
    Adatok = Park("felajanlas.txt")
    print("2. feladat")
    print("A felajánlások száma:",Adatok.felajánlásokszáma)
    print("3. feladat")
    print("A bejárat mindkét oldalán ültetők:", *Adatok.mindkétoldalonültetők)
    print("4. feladat")
    a = Adatok.ágyások[int(input("Adja meg az ágyás sorszámát! "))]
    print("A felajánlók száma:", a.felajánlásokszáma)
    if a.elsőszín:
        print("A virágágyás színe, ha csak az első ültet:", a.elsőszín)
        print("A virágágyás színei:",*a.összesszín )
    else:
        print("Ezt az ágyást nem ültetik be.")
    print("5. feladat")
    print(Adatok.megoldás)
    Adatok.színlista("szinek.txt")

if __name__ == "__main__": main()



