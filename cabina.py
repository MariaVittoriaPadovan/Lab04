class Cabina:
    def __init__(self, codice, numLetti, ponte, prezzo):
        self.codice = codice
        self.numLetti = int(numLetti)
        self.ponte = int(ponte)
        self.prezzo = float(prezzo)

        self.disponibile= True #inizializzo la cabina a libera per poi gestire le prenotazioni
        self.passeggero= None #all'inizio non ho nessun passeggero nella cabina


    def assegna_passeggero(self, passeggero):

        if not self.disponibile: #potevo anche non metterla perché l'ho già controllato in crociera.py
            raise Exception('Non disponibile')

        self.disponibile = False
        self.passeggero = passeggero

    def __lt__(self, altra):
        return self.prezzo < altra.prezzo

    def __str__(self):
        if self.disponibile:
            stato = "Disponibile"
        else:
            stato= f"Assegnata a {self.passeggero.nome} {self.passeggero.cognome}"

        return f"{self.codice}: Standard | {self.numLetti} letti - Ponte {self.ponte} - Prezzo {self.prezzo}€ - {stato}"


class CabinaAnimale(Cabina):
    def __init__(self, codice, numLetti, ponte, prezzo, numAnimali):
        super().__init__(codice, numLetti, ponte, prezzo) #richiamo le informazioni dalla classe padre

        self.numAnimali = int(numAnimali)

        self.prezzo = float(prezzo) * (1 + 0.10 * self.numAnimali)


    def __str__(self):
        if self.disponibile:
            stato = "Disponibile"
        else:
            stato= f"Assegnata a {self.passeggero.nome} {self.passeggero.cognome}"

        return f"{self.codice}: Animale | {self.numLetti} letti - Ponte {self.ponte} - Prezzo {self.prezzo}€ - Max Animali {self.numAnimali} - {stato}"



class CabinaDeluxe(Cabina):
    def __init__(self, codice, numLetti, ponte, prezzo, tipo):
        super().__init__(codice, numLetti, ponte, prezzo)

        self.tipo = tipo

        self.prezzo= float(prezzo) * 1.20


    def __str__(self):
        if self.disponibile:
            stato = "Disponibile"
        else:
            stato= f"Assegnata a {self.passeggero.nome} {self.passeggero.cognome}"

        return f"{self.codice}: Deluxe | {self.numLetti} letti - Ponte {self.ponte} - Prezzo {self.prezzo}€ - Tipo {self.tipo} - {stato}"
