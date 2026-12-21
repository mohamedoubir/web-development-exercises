const inventaire = {
    products : [],
    ajouterProduit : function (nom, prix, qty) {
        this.products.push({"nom":nom,"prix":prix,"qt":qty})
    },
    afficherInventaire : function (){
        this.products.forEach(x=>console.log(x))
    },
    valeurTotale : function (){
        let tot=this.products.reduce((s,n)=>s+n.prix*n.qt,0)
        return tot
    },
    supprimerProduit : function (nom){
        let sup=this.products.filter(x=>x.nom!=nom)
        return sup
    }
}
inventaire.ajouterProduit("Stylo", 1.50, 10);
inventaire.ajouterProduit("Cahier", 2.50, 5);
inventaire.afficherInventaire();
console.log(inventaire.valeurTotale());
console.log(inventaire.supprimerProduit("Cahier"));



 