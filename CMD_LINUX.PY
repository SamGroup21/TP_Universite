#grep "processor" /proc/cpuinfo | wc -l /RECHERCHER LE NOMBRE DE PROCESSEUR PRESENT DANS CE REPERTOIRE
#ls /bin/ g* | wc -l : le nobre de fichier qui commence par g

#TP4 INITIATION AY DEVELOPPEMENT
#1
for ((; ;))
do
   echo"Bonjour"
   
done

#2

compteur=0

for element in *
do
    compteur=$((compteur + 1))
done

echo "Nombre de fichiers et sous-répertoires : $compteur"

#3
#!/bin/bash

echo "Entrez un entier n :"
read n

puissance=1

for (( i=1 ; i<=n ; i++ ))
do
    puissance=$((puissance * 2))
done

echo "2 puissance $n = $puissance"

#3 while et until

while true ; do echo "Bonjour !" ; done

until false ; do echo "Bonjour !" ; done

#puissance avec while

read -p "Entrez un entier : " n
p=1
while [ $p -lt $n ] ; do
    echo $p
    p=$((p * 2))
done

#puissance avec until

read -p "Entrez un entier : " n
p=1
until [ $p -ge $n ] ; do
    echo $p
    p=$((p * 2))
done

#exercice 3 avec case

read -p "Entrez un opérateur (+ ou *) : " op
read -p "Entrez le premier entier : " a
read -p "Entrez le second entier : " b

case "$op" in
    "+") echo $((a + b)) ;;
    "*") echo $((a * b)) ;;
    *) echo "Opérateur non reconnu" ;;
esac




jour=$(date +%u)

case $jour in
    1) echo "Lundi" ;;
    2) echo "Mardi" ;;
    3) echo "Mercredi" ;;
    4) echo "Jeudi" ;;
    5) echo "Vendredi" ;;
    6) echo "Samedi" ;;
    7) echo "Dimanche" ;;
esac



read -p "Entrez le chemin du fichier : " chemin

if [ ! -e "$chemin" ]; then
    echo "Ce fichier n'existe pas."
else
    info=$(ls -ld "$chemin")
    case "$info" in
        -*) echo "Fichier régulier" ;;
        d*) echo "Répertoire" ;;
        l*) echo "Lien symbolique" ;;
        p*) echo "Tube nommé (FIFO)" ;;
        c*) echo "Périphérique en mode caractère" ;;
        b*) echo "Périphérique en mode bloc" ;;
        s*) echo "Socket" ;;
        *)  echo "Autre type de fichier" ;;
    esac
fi


#exercice 4
 
#1


i=1
for p in "$@"; do
    echo "Le paramètre $i est $p."
    i=$((i + 1))
done

echo "Le script a reçu $# paramètres."



#2

nb_opt=0
nb_param=0

for arg in "$@"; do
    case "$arg" in
        -*)
            nb_opt=$((nb_opt + 1))
            echo "L'option $nb_opt est $arg."
            ;;
        *)
            nb_param=$((nb_param + 1))
            echo "Le paramètre $nb_param est $arg."
            ;;
    esac
done

echo "Le script a reçu $nb_opt options et $nb_param paramètres."


#exercice 5

#1
chaine="France,Paris"
element1="${chaine%,*}"   # Supprime la virgule et tout ce qui suit -> France
element2="${chaine#*,}"   # Supprime tout ce qui précède et la virgule -> Paris



#!/bin/bash

# Question 4 : Emplacement du fichier et vérification de sa présence
FICHIER="./capitales.txt"

if [ ! -f "$FICHIER" ]; then
    echo "Erreur : Le fichier $FICHIER est introuvable." >&2
    exit 1
fi

# Question 3 : Vérification du nombre de paramètres (doit être égal à 2)
if [ $# -ne 2 ]; then
    echo "Usage : $0 -v <ville> | -p <pays>"
    exit 1
fi

option="$1"
cible="$2"

# Question 2 : Traitement selon l'option choisie
case "$option" in
    -v)
        # Recherche d'une ligne se terminant par ",ville" (insensible à la casse avec -i)
        ligne=$(grep -i ",${cible}$" "$FICHIER")
        if [ -z "$ligne" ]; then
            echo "La ville '$cible' n'est pas dans la base."
            exit 1
        fi
        pays="${ligne%,*}"
        capitale="${ligne#*,}"

        read -p "Quel est le pays dont la capitale est $capitale ? " reponse
        if [ "${reponse,,}" = "${pays,,}" ]; then
            echo "Bravo ! C'est exact."
        else
            echo "Faux ! La bonne réponse était : $pays."
        fi
        ;;

    -p)
        # Recherche d'une ligne commençant par "pays,"
        ligne=$(grep -i "^${cible}," "$FICHIER")
        if [ -z "$ligne" ]; then
            echo "Le pays '$cible' n'est pas dans la base."
            exit 1
        fi
        pays="${ligne%,*}"
        capitale="${ligne#*,}"

        read -p "Quelle est la capitale de $pays ? " reponse
        if [ "${reponse,,}" = "${capitale,,}" ]; then
            echo "Bravo ! C'est exact."
        else
            echo "Faux ! La bonne réponse était : $capitale."
        fi
        ;;

    *)
        # Question 3 : Mauvaise option (ni -v ni -p)
        echo "Option invalide : $option"
        echo "Usage : $0 -v <ville> | -p <pays>"
        exit 1
        ;;
esac



#exercice 6


#1 Pour supprimer en une seule ligne les fichiers se terminant par ~,
#encadrés par #...#, ainsi que les extensions
#rm -f *~ \#*\# *.{log,aux,bbl}

#2,3,4,5

#!/bin/bash

# Vérification du nombre d'arguments (doit être exactement 2 : option + type)
if [ $# -ne 2 ]; then
    echo "Usage : $0 <-i|-f> <emacs|log|latex|tout>" >&2
    exit 1
fi

opt="$1"
type="$2"

# Vérification de la validité de l'option (-i ou -f)
if [ "$opt" != "-i" ] && [ "$opt" != "-f" ]; then
    echo "Erreur : option '$opt' invalide (attendu : -i ou -f)." >&2
    echo "Usage : $0 <-i|-f> <emacs|log|latex|tout>" >&2
    exit 1
fi

# Définition des motifs de fichiers selon le type demandé
case "$type" in
    emacs)
        fichiers="*~ #*#"
        ;;
    log)
        fichiers="*.log"
        ;;
    latex)
        fichiers="*.log *.aux *.bbl"
        ;;
    tout)
        fichiers="*~ #*# *.log *.aux *.bbl"
        ;;
    *)
        echo "Erreur : type '$type' inconnu." >&2
        echo "Usage : $0 <-i|-f> <emacs|log|latex|tout>" >&2
        exit 1
        ;;
esac

# Exécution de rm avec redirection d'erreur uniquement pour -f
if [ "$opt" = "-f" ]; then
    rm -f $fichiers 2> /dev/null
else
    rm -i $fichiers
fi


#6

echo 'export PATH="$PATH:."' >> ~/.bashrc













