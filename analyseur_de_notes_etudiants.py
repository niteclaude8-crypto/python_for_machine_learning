import statistics as st
import math as math
import random as rd

etudiants = [
    {
        "nom":"Alice",
        "notes":[15,12,18,14],
    },
    {
        "nom":"Bob",
        "notes":[8,11,9,13],
    },
    {
        "nom":"Chloé",
        "notes":[17,19,16,18],
    },
    {
        "nom":"David",
        "notes":[10,14,12,9,],
    },
    {
        "nom":"Emma",
        "notes":[6,8,11,7],
    },
    
]

names = [
    "Patrick", "Paul", "Philippe", "Pierre", "Quentin", "Raphaël", "Raymond", "Rémi", "René", "Richard",
    "Robert", "Robin", "Roger", "Roland", "Romain", "Samuel", "Sébastien", "Serge", "Simon", "Stéphane",
    "Sylvain", "Théo", "Thibaut", "Thierry", "Thomas", "Tristan", "Valentin", "Victor", "Vincent", "Xavier",
    "Yann", "Yannick", "Yves", "Adèle", "Agnès", "Alice", "Amandine", "Amélie", "Anaïs", "Andrée",
    "Angèle", "Anne", "Annette", "Audrey", "Aurélie", "Béatrice", "Bernadette", "Brigitte", "Carine", "Carole",
    "Caroline", "Catherine", "Cécile", "Céline", "Chantal", "Charlotte", "Chloé", "Christelle", "Christine", "Claire",
    "Claudine", "Colette", "Corinne", "Danielle", "Delphine", "Denise", "Diane", "Édith", "Éliane", "Élise",
    "Élodie", "Émilie", "Emma", "Estelle", "Évelyne", "Fabienne", "Fatima", "Florence", "Françoise", "Frédérique",
    "Gabrielle", "Geneviève", "Géraldine", "Ghislaine", "Hélène", "Inès", "Irène", "Isabelle", "Jacqueline", "Jeanne",
    "Jessica", "Josiane", "Julie", "Juliette", "Karine", "Laetitia", "Laure", "Laurence", "Léa", "Louise"
]

moyennes = [] 
ecart_type_tab= []

def analyse ():
    print(" ")
    print(" ========================== Analyseur de notes d'etudiants ====================== ")
    print(" ")
    print(etudiants)
    print(" ")
    
    print(" ========================== Moyenne ====================== ")
    print(" ")

    def moyenne(e,moy):
        for etudiant in e:
            print(etudiant["nom"] , " a une moyenne de : " , st.mean(etudiant["notes"]))
            print()
            moy.append(st.mean(etudiant["notes"]))
        
    moyenne(etudiants,moyennes)
    print("les moyennes sont : " ," " , moyennes)
    print(" ")
    print(" ========================== Ecart type ====================== ")
    print(" ")

    def ecart_type(e,moy_tab,n=0,moy=0,dif_carre=0,somme=0,ect=0):
        for index , etudiant in enumerate(e):
            
            n= len(etudiant["notes"])
            #print(n)
            
            moy = moy_tab[index]
            
            #print("moy " ,moy)
            
            for note in etudiant["notes"]:
                        #print("number" , e[i]["notes"][j])  
                        dif_carre=(note - moy) **2
                        #print("difference au carre" ,dif_carre)
                        somme +=dif_carre
                        #print("somme des dif carre" ,somme)
                        
            ect = math.sqrt(somme/n)
            somme = 0
            print(etudiant["nom"] , " a comme ecartype :" , ect , " et comme moyenne " , moy)
            print(" ")
            ecart_type_tab.append(ect)
        
    ecart_type(etudiants,moyennes)
    print(" ")
    print("les ecartypes sont : " ,ecart_type_tab)
    print(" ")
    print(" ========================== Min Max Median ====================== ")
    print(" ")

    def min_max_median (e):
        for etudiant in e:
            min_note=min(etudiant["notes"])
            max_note=max(etudiant["notes"])
            etudiant["notes"].sort(reverse=False)
            mediane = st.median(etudiant["notes"])
            
            print(f"========================= { etudiant["nom"] } ========================")
            
            print(
                f"la note maximal de l'etudiant {etudiant["nom"]} est de {max_note} , sa note minimal est de {min_note}."
            )
            print(" ")
            print(
                f"Voici ses notes trier de la plus grande note à la plus petite {etudiant["notes"]} est la mediane {mediane}"
            )
            print(" ")
        
    min_max_median(etudiants)

    print(" ")
    print(" ========================== Rapport des etudiants ====================== ")
    print(" ")

    def rapport(e,moy):
        for index , etudiant in enumerate(e):
            nom_etudiant = etudiant["nom"]
            moyenne_etudiant = moy[index]
            
            if(moyenne_etudiant < 10):
                print(
                    f" l'etudiant {nom_etudiant} a échoué(e) et a obtenue {moyenne_etudiant}"
                )
                print(" ")
            elif (moyenne_etudiant >= 10 and moyenne_etudiant < 14):
                print(
                    f" l'etudiant {nom_etudiant} est passé(e) avec une mention passable et a obtenue {moyenne_etudiant}"
                )
                print(" ")
            elif (moyenne_etudiant >= 14 and moyenne_etudiant < 16):
                print(
                    f" l'etudiant {nom_etudiant} est passé(e) avec une mention bien et a obtenue {moyenne_etudiant}"
                )
                print(" ")
            else:
                print(
                    f" l'etudiant {nom_etudiant} a reussi avec une mention très bien et a obtenue {moyenne_etudiant}"
                )
                print(" ")

    rapport(etudiants , moyennes)

    print(" ")
    print(" ========================== Rapport final de la classe ====================== ")
    print(" ")

    def rapport_final(e,moy,ect):
        meilleur_etudiant = 0
        meilleur_moyenne = max(moy)
        regulier_etudiant = 0
        regulier_moyenne = min(ect)
        som=0
        
        for index , moyenne_etudiant in enumerate(moy):
            som+=moyenne_etudiant
            if(meilleur_moyenne == moyenne_etudiant):
                meilleur_etudiant = index
                
        for index , regulier in enumerate(ect):
            if(regulier_moyenne == regulier):
                regulier_etudiant = index
        
        moy_classe = som / len(moy)
        
        print(
            f"la moyenne general de la classe est de {moy_classe}"
        )
        print(" ")
        print(
            f"le meilleur etudiant est {e[meilleur_etudiant]["nom"]}"
        )
        print(" ")
        print(
            f"l'etudiant le plus regulier est {e[regulier_etudiant]["nom"]}"
        )
        print(" ")
        
    rapport_final(etudiants,moyennes,ecart_type_tab)   

    for moy , etc in zip(moyennes , ecart_type_tab):
        x = rd.randrange(100)
        f = lambda z : ( z - moy) / etc
        
        print(
            f"fonction qui centre reduit les moyennes de la classe pour z = {x} : {f(x)}"
        )
        
def generer (e):
    num_etudiant_generer = int(input("combien d'etudiants souhaitez-vous générer ? : "))
    for n in range(num_etudiant_generer):
        etudiant = {
            "nom":"",
            "notes":[]
        }
        nom_etudiant = rd.choice(names)
        etudiant["nom"] = nom_etudiant
        for _ in range(4):
            notes_etudiant = rd.randint(0,20)
            etudiant["notes"].append(notes_etudiant)
        e.append(etudiant)
    print("vos nouveaux etudiants ont été ajouté et enregistré")
    print(" ")
            

while True :
    choice = input("voulez-vous faire l'analyse avec les etudiants déjà enregistré ou voulez-vous en générer en plus ? 1/2 : ")

    match(choice):
        case "1":
            print(" ")
            analyse()
            print(" ")
        case "2":
            print(" ")
            generer(etudiants)
            print(" ")
        case _:
            print("repondez par 1 ou 2")