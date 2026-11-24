import random
from datetime import datetime

class Server:
    def __init__(self, hostname: str, os: str, deployYear: int, warrantyYear = 0, storageFree = 100):
        self.hostname = hostname
        self.os = os
        self.deployYear =  deployYear
        self.warrantyYear = warrantyYear
        self.storageFree = storageFree

    def __str__(self):
        return f"{self.hostname} ({self.os}:{self.deployYear}) - volné místo: {self.storageFree}%."
    
    def selfdata(self):
        misto = random.randint(5,20)
        self.storageFree -= misto
        if self.storageFree >= misto:
            return f"Na server {self.hostname} se uložila data (zabráno {misto}%). Zbývá mu {self.storageFree}% místa."
        else:
            return f"Chyba: na serveru {self.hostname} není místo! Potřeba {misto}% ale zbývá jenom {self.storageFree}%."
    
    def cleandisk(self):
            cisty = 100 - self.storageFree
            self.storageFree = 100
            return f"Disky na serveru {self.hostname} byly vyčištěny. Uvolnilo se {cisty}% místa."
    
    def warrantycheck(self):
         if self.warrantyYear < datetime.now().year: 
              return f"Záruka už není platná. Konec záruky byl v roce {self.warrantyYear}."
         else:
            zbytek = self.warrantyYear - datetime.now().year
            return f"Server je stále v záruce. Obnova záruky bude v roce: {zbytek}."
         
Jozin = Server("Jóžinův servr, co na tom?", "Asi Lyjnux nebo co, kdo si to má pamatovat?", 2019, 2020, 10)
print(Jozin)
print(Jozin.selfdata())
print(Jozin.cleandisk())
print(Jozin.warrantycheck())
print("----"*40)

KompJozin = Server("Server kompetentního Jožina", "Linux Ubuntu", 2018, 2026, 100)
print(KompJozin)
print(KompJozin.selfdata())
print(KompJozin.cleandisk())
print(KompJozin.warrantycheck())
print("----"*40)

class serverroom:
    def __init__(self,name):
      self.name = name
      self.servers = []

    def addserver(self,server: Server):
     self.servers.append(server)
     return f"Do server-room byl přidaný server: {server.hostname}."
    
    def showservers(self):
        if len(self.servers)==0:
            print(f"Server {self.name} je prázdný!")
        else:
            print(f"Servery v server-room {self.name}:")
            for server  in self.servers:
                print("--->",server)


    def oldestserver(self):
        if len(self.servers) == 0:
            return None
        else: 
            oldest = min(self.servers, key= lambda server: server.deployYear)
            return oldest
        
    def avgstorage(self):
        if len(self.servers) == 0:
            return 0
        return sum(server.storageFree for server in self.servers) / len(self.servers)
    
serverovna = serverroom("Jóžinova z bažinova")

print(serverovna.addserver(Jozin))
print(serverovna.addserver(KompJozin))
print(serverovna.showservers())
