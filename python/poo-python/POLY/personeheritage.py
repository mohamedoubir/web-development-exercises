class persone:
    def __init__(self,nom,prenom,phone,email):
        self.phone=phone
        self.nom=nom
        self.email=email
        self.prenom=prenom
    def __str__(self):
        return f"le nom est {self.nom} prenom est {self.prenom} le numero de tel est {self.phone} l'email est {self.email}"
    
class travailleur:
    def __init__(self,nom,prenom,phone,email,disipline):
        super().__init__(self,nom,prenom,phone,email)
        self.disipline=disipline
        
    