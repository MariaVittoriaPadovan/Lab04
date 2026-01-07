class Passeggero:
    def __init__(self, codice, nome, cognome):
        self.codice = codice
        self.nome = nome
        self.cognome = cognome


    def __str__(self): #metodo per stampare direttamente il passeggero
        return f"{self.codice}: {self.nome} {self.cognome}"

    def __eq__(self, altro):
        return isinstance(altro, Passeggero) and self.codice == altro.codice
        #modo per dire che due passeggeri sono uguali se il loro codice è uguale
