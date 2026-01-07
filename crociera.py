import csv
from cabina import Cabina, CabinaAnimale, CabinaDeluxe
from passeggero import Passeggero

class Crociera:
    def __init__(self, nome):
        """Inizializza gli attributi e le strutture dati"""

        self._nome=nome

        self.cabine=[]
        self.passeggeri=[]

    """Aggiungere setter e getter se necessari"""
    @property
    def nome(self): #metodo getter
        return self._nome

    @nome.setter
    def nome(self, nome): #metodo setter
        self._nome = nome

    def carica_file_dati(self, file_path):
        """Carica i dati (cabine e passeggeri) dal file"""
        self.cabine.clear()
        self.passeggeri.clear()

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)

                for riga in reader:
                    if not riga: #controllo che la riga non sia vuota
                        continue

                    codice = riga[0]
                    if codice.startswith("CAB"):
                        if len(riga) == 4: #allora è una cabina standard
                            cabina = Cabina(*riga) #tutti gli elementi della riga
                        elif len(riga) == 5:
                            if riga[4].isdigit():
                                cabina = CabinaAnimale(*riga)
                            else:
                                cabina = CabinaDeluxe(*riga)
                        self.cabine.append(cabina)

                    elif codice.startswith("P"):
                        nome, cognome = riga[1:]
                        ''' 
                        è come fare
                        codice_passeggero = riga[0]
                        nome = riga[1]
                        cognome = riga[2]
                        '''
                        passeggero= Passeggero(codice, nome, cognome)
                        self.passeggeri.append(passeggero)

        except FileNotFoundError:
            print(f'File {file_path} non trovato.')


    def _trova_cabina(self, codice_cabina):
        return next((c for c in self.cabine if c.codice == codice_cabina), None)

    def _trova_passeggero(self, codice_passeggeri):
        return next((p for p in self.passeggeri if p.codice == codice_passeggeri), None)

    def assegna_passeggero_a_cabina(self, codice_cabina, codice_passeggero):
        """Associa una cabina a un passeggero"""

        cabina = self._trova_cabina(codice_cabina)
        passeggero = self._trova_passeggero(codice_passeggero)

        #verifico tutte le eccezioni
        if not cabina:
            raise Exception('Cabina non esistente')
        if not passeggero:
            raise Exception('Passeggero non esistente')
        if not cabina.disponibile:
            raise Exception('Cabina non disponibile')

        for c in self.cabine:
            if passeggero == c.passeggero: #uso la funzione eq in passeggero
                raise Exception('Passeggero è già stato assegnato ad una cabina')

        cabina.assegna_passeggero(passeggero)


    def cabine_ordinate_per_prezzo(self):
        """Restituisce la lista ordinata delle cabine in base al prezzo"""

        return sorted(self.cabine) #legato alla funzione lt nella classe cabina


    def elenca_passeggeri(self):
        """Stampa l'elenco dei passeggeri mostrando, per ognuno, la cabina a cui è associato, quando applicabile """

        for p in self.passeggeri:
            res= f"- {p}"#stringa temporanea, la prima parte della stringa che poi stamperò

            for c in self.cabine:
                if p == c.passeggero: #utilizzo il metodo eq di passeggero
                    res = f"{res} --> Assegnato alla cabina: {c.codice}"
                    break

            print(res)
