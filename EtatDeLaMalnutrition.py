---
title: "SAE2 : ETUDE DE SANTE PUBLIQUE"
author: "FOFANA Amadou & Ally-Seydi & BAKAYOKO Lassina & MOUAFO Andre"
date: "2025-10-29"
output: word_document
---

#--------------2. Présentation de l’article scientifique---------------------
#------------------- a. Objectif ------------------------
L’article vise à analyser les projections mondiales de sécurité alimentaire jusqu’en 2050. Les auteurs compilent et comparent 57 études (publiées entre 2000 et 2018) pour mieux comprendre les incertitudes et les facteurs déterminants de la demande alimentaire mondiale et du risque de faim.
#------------------- b. Méthode -----------------------
L’étude utilise une revue systématique et une méta-analyse pour rassembler les résultats de nombreuses recherches.
Les auteurs ont analysé 593 prévisions sur la demande alimentaire et 358 sur la population menacée par la faim.
Ils ont étudié deux grands types de scénarios : les SSP (Shared Socioeconomic Pathways), qui décrivent différents futurs possibles selon le niveau de développement, d’inégalités et de durabilité des sociétés et les RCP (Representative Concentration Pathways), qui représentent les scénarios de changement climatique (dont RCP8.5, le plus pessimiste).
#------------------ c. Résultats --------------------
# Dans la partie résultat, vous inclurez une figure qui vous a semblé important et expliquerait la figure
 1. Évolution prévue de la demande alimentaire
Consommation par habitant : +0 à +20 % selon les scénarios
 → Les scénarios durables (SSP1) et technologiques (SSP5) affichent les meilleures performances.
2. Population mondiale à risque de faim
Variation entre 2010 et 2050 :
Sans changement climatique : −91 % à +8 %
Avec changement climatique : −91 % à +30 %
 → Les scénarios durables (SSP1) réduisent fortement la faim,
 tandis que les scénarios inégalitaires (SSP3) montrent une stagnation

#-------------- d. Discussion ----------------------
Les résultats montrent que la sécurité alimentaire mondiale pourrait s’améliorer d’ici 2050, mais de façon très inégale selon les trajectoires économiques, démographiques et environnementales.Les scénarios durables (SSP1) réduisent drastiquement la faim et stabilisent la demande. Les scénarios inégalitaires (SSP3) ou soumis à un fort réchauffement (RCP8.5) maintiennent des zones à risque élevé. Le changement climatique accentue la variabilité mais ne renverse pas totalement la tendance générale d’amélioration. L’article souligne la nécessité de politiques intégrées combinant :la réduction des inégalités, la transition vers des régimes alimentaires durables, et la prise en compte du climat dans les stratégies de sécurité alimentaire.

# ---------------------- 4. Retour et recommandations ----------------
# a. Difficultés dans le traitement des données
Les Difficultés rencontrés dans le traitement des donnée est tout d'abord
la comprehension des différentes variables de chaque fichier et aussi la colonne des variables
n'étais pas compréhensible il fallait fait des calculer pour trouver des bonnes valeurs .
tels que dans la colonne de la population il fallait multiplier par 1000 la colonne valeur et aussi la colonne valeur de la sous_nutrition par 1000000. il avait beaucoup de vaeur null donc on a du remplacer tout les valeurs null par 0
# b. Pistes pour l’amélioration de l’étude (non-réalisé par manque de temps ou manque de données)
pour l'amelioration du travail on pouvait regrouper les differents pays qui sont plus en sous_nutrion
par methode k-means et aussi faire fait de l'ACP pour comprendre les relations entre les individus
et les variables
# ----------------5. Conclusion avec ouverture. -------------------
En couclusion nous retenons que Les résultats montrent la sécurité alimentaire mondiale pourrait s’améliorer d’ici 2050,
mais de façon très inégale selon les trajectoires économiques, démographiques et environnementales.
Est-ce
#---------------------- I-Traitement et analyse des données -----------------
#------------------ PARTIE 1 --------------------

# Importations de bibliothèque
import pandas as pd
import numpy as np

# Lecture et analyse du fichier aide_alimentaire.csv
aide_alimentaire = pd.read_csv('E:/BUT3-SAE5.EMS.01 Mener une étude statistique dans un domaine d’application/SAE2_EtatDeLaMalnutritionDansLeMonde/Data_FAO/aide_alimentaire.csv')
aide_alimentaire.head()

# Rénommage des colonnes du fichier aide_alimentaire.csv
aide_alimentaire = aide_alimentaire.rename(columns={"Pays bénéficiaire": "Pays", "Valeur": "Quantité (t)"})
aide_alimentaire.head()

# Information sur le fichier
aide_alimentaire.info()

# Lecture et analyse du fichier population.csv
population = pd.read_csv('E:/BUT3-SAE5.EMS.01 Mener une étude statistique dans un domaine d’application/SAE2_EtatDeLaMalnutritionDansLeMonde/Data_FAO/population.csv')
population.head()

# Multiplions la colonne Ptot par 1000 pour obtenir des millions
population = population.rename(columns={"Zone": "Pays", 'Valeur': 'Ptot (M)'})
population['Ptot (M)'] = population['Ptot (M)'] * 1000
population.head()

# Information sur le fichier population.csv
population.info()

# Lecture et analyse du fichier sous_nutrition.csv
sous_nutrition = pd.read_csv('E:/BUT3-SAE5.EMS.01 Mener une étude statistique dans un domaine d’application/SAE2_EtatDeLaMalnutritionDansLeMonde/Data_FAO/sous_nutrition.csv')
sous_nutrition.head()

# Rénommage des colonnes
sous_nutrition = sous_nutrition.rename(columns={"Zone": "Pays", 'Valeur': 'Personnes en sous alimentation (M)'})
sous_nutrition.head()
#sous_nutrition.to_csv('D:/BUT3-SAE5.EMS.01 Mener une étude statistique dans un domaine d’application/SAE2_EtatDeLaMalnutritionDansLeMonde/sous_nutrition.csv', index=False)

#On ne pouvais pas changer la colonne 2 en float à cause de la présence du caractère "<", nous avons donc remplacer ce caractère pour pouvoir mettre en float. Et l'on a decidé de passer la valeur <0.1 en 0, pour ne pas fausser les résultats.

sous_nutrition['Personnes en sous alimentation (M)'] = (
    sous_nutrition['Personnes en sous alimentation (M)']
    .replace(regex=True, to_replace=r'[^0-9.\-]', value=r'')
)

sous_nutrition['Personnes en sous alimentation (M)'] = (
    sous_nutrition['Personnes en sous alimentation (M)'].replace('0.1', '0')
)
sous_nutrition.head()
sous_nutrition['Personnes en sous alimentation (M)'] = sous_nutrition['Personnes en sous alimentation (M)'].astype(float)
sous_nutrition.dtypes

# Nous allons ensuite multiplie la colonne Personne en sous alimentation  par 1.000.000 pour obtenir des millions.
sous_nutrition['Personnes en sous alimentation (M)'] = sous_nutrition['Personnes en sous alimentation (M)'] * 1000000
sous_nutrition.head()

# Nous allons remplacé les années sur "trois ans" par l'année du milieu.
sous_nutrition['Année'] = sous_nutrition['Année'].replace(
    ['2012-2014', '2013-2015', '2014-2016', '2015-2017', '2016-2018', '2017-2019'],
    ['2013', '2014', '2015', '2016', '2017', '2018']
)
sous_nutrition.head()

sous_nutrition['Année'] = sous_nutrition['Année'].astype(int)


# Information sur le fichier sous_nutrition
sous_nutrition.info()
# Lecture et analyse du fichier dispo_alimentaire.csv
dispo_alimentaire = pd.read_csv('E:/BUT3-SAE5.EMS.01 Mener une étude statistique dans un domaine d’application/SAE2_EtatDeLaMalnutritionDansLeMonde/Data_FAO/dispo_alimentaire.csv')
dispo_alimentaire.head()

dispo_alimentaire = dispo_alimentaire.rename(columns={"Zone": "Pays"})
dispo_alimentaire.head()

# Remplaçons tout les NA par 0
dispo_alimentaire = dispo_alimentaire.fillna(0)
dispo_alimentaire.head()

# Information sur le fichier dispo_alimentaire
dispo_alimentaire.info()


#-------------- II- Réponse aux questions ----------------
# Questions de Marc — le responsable de l’équipe
# 1. Proportion de personnes en état de sous-nutrition en 2017 dans le monde.
proportion = pd.merge (sous_nutrition, population, how='inner', on=['Pays', 'Année'])
proportion.head()


proportion = proportion.loc[proportion['Année'] == 2017, :]
proportion.head()


proportion_sous_alimentation_2017 = round(((proportion['Personnes en sous alimentation (M)'].sum())/(proportion['Ptot (M)'].sum()))*100, 0)
print('En 2017, il y a', proportion_sous_alimentation_2017, '% de personne en sous-nutrition dans le monde.')

# 2. Le nombre théorique de personnes qui pourraient être nourries. Nous devons pouvoir calculer ça à partir de la disponibilité alimentaire mondiale.

population_2017 = population.loc[population['Année'] == 2017, :]
population_2017.head()

# Pour 2017, je regroupe la disponibilité alimentaire (par personne) par pays et j'y joins la population totale du pays.
# Filtrage pour trouver la Disponibilité alimentaire (Kcal/personne/jour)

pays_kcal = dispo_alimentaire.iloc[:, 0:6]
pays_kcal = pays_kcal.groupby('Pays').agg('sum')
pays_kcal = pd.merge(pays_kcal, population_2017, how='inner', left_on='Pays', right_on='Pays')
pays_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)']]

# Ensuite je crée une nouvelle colonne où j'obtiens la disponibilité alimentaire totale par pays pour tous les habitants.
pays_kcal['dispo_par_pays'] = pays_kcal['Disponibilité alimentaire (Kcal/personne/jour)'] * pays_kcal['Ptot (M)']
pays_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)', 'dispo_par_pays']]


#Enfin j'aditionne toutes les disponibilité alimentaire mondiale d'une journée et divise ce total par 2400 kcal, car d'après ce site (https://www.vidal.fr/sante/nutrition/equilibre-alimentaire-adulte/recommandations-nutritionnelles-adulte.html) il s'agit d'un apport nutritionnel moyen recommandé.

nbre_theorique = round((pays_kcal['dispo_par_pays'].sum())/2400, 0)
print("En théorie, la disponibilité alimentaire mondiale d'une journée permettrait de nourrir", nbre_theorique, "personnes")



# 3. Même question pour la disponibilité alimentaire des produits végétaux.
# Nous allons filtré dans un premier temps sur l'origine végétale.

vegetal_kcal = dispo_alimentaire.iloc[:, 0:6]
vegetal_kcal = vegetal_kcal.loc[vegetal_kcal['Origine'] == 'vegetale', :]
vegetal_kcal[['Pays', 'Origine', 'Disponibilité alimentaire (Kcal/personne/jour)']]


# Par la suite joins le fichier population et fait un regroupement par pays. puis calculer le disponibilité alimentaire végétale totale par pays.

vegetal_kcal = vegetal_kcal.groupby('Pays').agg('sum')
vegetal_kcal = pd.merge(vegetal_kcal, population_2017, how='inner', left_on='Pays', right_on='Pays')
vegetal_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)']]



vegetal_kcal['Dispo vege par pays'] = vegetal_kcal['Disponibilité alimentaire (Kcal/personne/jour)'] * pays_kcal['Ptot (M)']
vegetal_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)', 'Dispo vege par pays']]



nbre_theorique_vege = round((vegetal_kcal['Dispo vege par pays'].sum())/2400, 2)
print("En théorie, la disponibilité alimentaire végétale mondiale d'une journée permettrait de nourrir", nbre_theorique_vege, "personnes")



# 4. L’utilisation de la disponibilité intérieure, en particulier la part qui est attribuée à l’alimentation animale, celle qui est perdue et celle qui est concrètement utilisée pour l'alimentation humaine.

Pour calculer ces proportions je vais utiliser la formule suivante (issue du fichier sur la disponibilité alimentaire) :
Nourriture + Aliments pour animaux + Perte + Semence + Traitement + Autres utilisations =
Disponibilité intérieure = Production + Importation + Variation du stock - Exportation


part_alim_animale = round ((dispo_alimentaire['Aliments pour animaux'].sum() / dispo_alimentaire['Disponibilité intérieure'].sum()) * 100, 2)
print("La part attribuée à l'alimentation animale est de", part_alim_animale, "%")

part_pertes = round ((dispo_alimentaire['Pertes'].sum() / dispo_alimentaire['Disponibilité intérieure'].sum()) * 100, 2)
print("La part attribuée aux pertes est de", part_pertes, "%")

part_alim_humaine = round ((dispo_alimentaire['Nourriture'].sum() / dispo_alimentaire['Disponibilité intérieure'].sum()) * 100, 2)
print("La part concrètement utilisée pour l'alimentation humaine est de", part_alim_humaine, "%")

Autres = 100-part_alim_animale+part_pertes+part_alim_humaine
print("La part concrètement utilisée pour Autre est de", part_alim_humaine, "%")

# Question de Mélanie — la chercheuse
# 1. Nous donnons les pays pour lesquels la proportion de personnes sous-alimentées est la plus forte en 2017

proportion_par_pays = proportion
proportion_par_pays['Proportion personnes sous-alimentées'] = round((proportion_par_pays['Personnes en sous alimentation (M)'] / proportion_par_pays['Ptot (M)']) * 100, 2)
proportion_par_pays[['Pays', 'Proportion personnes sous-alimentées']].sort_values('Proportion personnes sous-alimentées', ascending = False).head(10)


# 2. Les pays qui ont le plus bénéficié d’aide depuis 2013

aide_totale = aide_alimentaire[['Quantité (t)', 'Pays']].groupby('Pays').sum()
aide_totale.sort_values('Quantité (t)', ascending=False).head(10)


# 3. Les pays ayant le plus/le moins de disponibilité/habitant
# Nous calculons d'abord la somme par pays de la disponibilité alimentaire par personne puis nous classons pour obternir les 10 premiers et les 10 derniers.

dispo_pays = dispo_alimentaire.sort_values('Disponibilité alimentaire (Kcal/personne/jour)').groupby('Pays', as_index=False)['Disponibilité alimentaire (Kcal/personne/jour)'].sum()
dispo_pays

dispo_pays.sort_values('Disponibilité alimentaire (Kcal/personne/jour)', ascending=False).head(10)

dispo_pays.sort_values('Disponibilité alimentaire (Kcal/personne/jour)', ascending=True).head(10)


Lors de mes recherches, j’ai découvert des chiffres intéressants sur l’utilisation des céréales,
notamment la répartition entre l’alimentation humaine (colonne Nourriture) et l’alimentation
pour animaux. La liste des céréales peut être trouvée en allant fouiller un peu dans l’onglet
Bilans alimentaires, sur le lien juste ci-dessus. Peux-tu approfondir ce point ?

# Nous allons selectionné à partir de la liste des végétaux, les différentes céréles présentes dans le fichier. puis les mettre dans une liste pour pouvoir trier seulement sur les céréales et faire le calcul de répartition globale entre nourriture et consommation animale.


produits = dispo_alimentaire.loc[dispo_alimentaire['Origine'] == 'vegetale', :]
produits.head()
produits['Produit'].unique()



liste_céréales = ['Blé', 'Céréales, Autres', 'Maïs', 'Millet', 'Orge', 'Riz (Eq Blanchi)', 'Seigle', 'Sorgho', 'Soja']
tab_cereales = dispo_alimentaire[dispo_alimentaire.Produit.isin(liste_céréales)]
tab_cereales.head()



tab_cereales = tab_cereales.groupby('Produit').sum()
tab_cereales



animaux = round((tab_cereales['Aliments pour animaux'].sum()/tab_cereales['Disponibilité intérieure'].sum()) * 100, 2)
print("Pourcentage d'utilisation de céréales pour l'alimentation animale :", animaux, "%")


humain = round((tab_cereales['Nourriture'].sum()/tab_cereales['Disponibilité intérieure'].sum()) * 100, 2)
print("Pourcentage d'utilisation de céréales pour l'alimentation humaine :", humain, "%")

Il y a un tiers des céréales qui sont utilisés pour nourrir les animaux qui seront ensuite manger à leur tour par des humains. Peut être serait-il mieux de réserver une plus grande part des céréales à la nourriture humaine directement.

#2. Enfin, je me souviens d’un exemple étonnant d’utilisation du manioc par la Thaïlande aux égards de la proportion de personnes en sous-nutrition. De mémoire ça concernait
l’exportation par rapport à la production… Peux-tu jeter un coup d’œil et nous faire un retour
?

manioc = dispo_alimentaire.loc[(dispo_alimentaire['Produit'] == 'Manioc') & (dispo_alimentaire['Pays'] == 'Thaïlande')]
manioc


# Utilisation de la methode np.asarray pour passer le vecteur manioc_exporte en float.

manioc_exporte = round((manioc['Exportations - Quantité'] / manioc['Production']) * 100, 2)
manioc_exporte = np.asarray(manioc_exporte, dtype=float)[0]
print("Proportion d'exportation du manioc par la Thaïlande :", manioc_exporte, "%")



proportion_thailande = proportion_par_pays.loc[proportion_par_pays['Pays'] == 'Thaïlande', :]
proportion_thailande

En faisant un simple produit en croix on se rend compte que si la Thaîlande gardait ses exportations de manioc elle pourrait multiplier par 30 l'apport calorique du manioc par personne par jour. Elle ferait baisser ainsi son taux de personnes en sous nutrition.


# ------------- Partie 2 --------------
# Visualisation Graphique

import matplotlib.pyplot as plt



sous_total_2017=proportion['Personnes en sous alimentation (M)'].sum()
pop_total_2017=proportion['Ptot (M)'].sum()



data_graph = ['']
plt.bar(data_graph, pop_total_2017, color = 'skyblue', edgecolor='black')
plt.bar(data_graph, sous_total_2017, color = 'orangered', label = "Personnes en état de sous nutrition", edgecolor='black')
plt.legend(loc="upper center",bbox_to_anchor=(0.5, -0.05))
plt.ylabel("Population (milliards de personnes)")
plt.title("Nombre de personnes en état de sous nutrition mondialement en 2017", fontsize = 8, fontweight = 'bold')
plt.show()

# Proportion de la population en sous-nutrition en 2017

sous_plot = [(pop_total_2017-sous_total_2017), sous_total_2017]
sous_labels = ['Personnes en état de nutrition standard','Personnes en état de sous-nutrition']
plt.figure(figsize = (2,2))
plt.pie(sous_plot, labels = sous_labels, autopct='%.1f%%',pctdistance=0.71,shadow=True, explode=(0, 0.3), textprops={'fontsize': 6})
plt.title('Proportion de la population en sous-nutrition en 2017', fontsize = 8, fontweight ='bold')
plt.show()

# Comparaison entre la population mondiale en 2017 et le nombre de personnes pouvant être nourries

n = nbre_theorique
p = pays_kcal['Ptot (M)'].sum()


import seaborn as sns

pop_plot = [p / 1_000_000_000, n / 1_000_000_000]
x_plot = ['Population mondiale', 'Personnes pouvant être nourries']

plt.figure(figsize=(7, 7))
sns.barplot(x=x_plot, y=pop_plot, hue=x_plot, dodge=False, palette='Set2', edgecolor='black', legend=False)

plt.ylabel("Nombre de personnes (en milliards)")
plt.title("Comparaison entre la population mondiale en 2017\net le nombre de personnes pouvant être nourries",
          fontsize=13, fontweight='bold')
for i, val in enumerate(pop_plot):
    plt.text(i, val + 0.05, f"{val:.2f}", ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.show()

# Comparaison entre Personnes pourrant être nourries que par des produits animaux et Personnes pourrant être nourries que par des produits végétaux en 2014

population_2014 = population.loc[population['Année'] == 2014, :]
population_2014.head()


vegetal_kcal = dispo_alimentaire.iloc[:, 0:6]
vegetal_kcal = vegetal_kcal.loc[vegetal_kcal['Origine'] == 'vegetale', :]
vegetal_kcal[['Pays', 'Origine', 'Disponibilité alimentaire (Kcal/personne/jour)']]


vegetal_kcal = vegetal_kcal.groupby('Pays').agg('sum')
vegetal_kcal = pd.merge(vegetal_kcal, population_2014, how='inner', left_on='Pays', right_on='Pays')
vegetal_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)']]


vegetal_kcal['Dispo vege par pays'] = vegetal_kcal['Disponibilité alimentaire (Kcal/personne/jour)'] * pays_kcal['Ptot (M)']
vegetal_kcal[['Pays', 'Disponibilité alimentaire (Kcal/personne/jour)', 'Année', 'Ptot (M)', 'Dispo vege par pays']]

nbre_theorique_vege = round((vegetal_kcal['Dispo vege par pays'].sum())/2400, 2)
print("En théorie, la disponibilité alimentaire végétale mondiale d'une journée permettrait de nourrir", nbre_theorique_vege, "personnes")


veg_x = ['','']
plt.figure(figsize = (7,7))
plt.bar(veg_x, n/1000000000, color = 'lightsalmon', label = "Personnes pourrant être nourries que par des produits animaux", edgecolor='black')
plt.bar(veg_x, nbre_theorique_vege/1000000000, color = 'lightgreen', label = "Personnes pourrant être nourries que par des produits végétaux", edgecolor='black')
plt.legend(loc="upper center",bbox_to_anchor=(0.5, -0.0))
plt.ylabel("Nombre de personnes (milliards)")
plt.title("Proportion de personnes qui pourrait être nourries mondialement en 2014", fontsize = 8, fontweight = 'bold')
plt.show()

# Visualisation de la disponibilité intérieure
# Création d'une table plus lisible à lire avec les infos dont on a besoin
dispo_alim_qte = dispo_alimentaire.drop(columns=['Disponibilité alimentaire (Kcal/personne/jour)','Disponibilité alimentaire en quantité (kg/personne/an)','Disponibilité de matière grasse en quantité (g/personne/jour)','Disponibilité de protéines en quantité (g/personne/jour)'])


# Ajout des colonnes "Pourcentage alimentation animale", "Pourcentage perdue" et "Pourcentage Alimentation humaine"
dispo_alim_qte['Pourcentage alimentation animale'] =  round(dispo_alim_qte['Aliments pour animaux']*100/dispo_alim_qte['Disponibilité intérieure'],2)
dispo_alim_qte['Pourcentage perdue'] =  round(dispo_alim_qte['Pertes']*100/dispo_alim_qte['Disponibilité intérieure'],2)
dispo_alim_qte['Pourcentage alimentation humaine'] =  round(dispo_alim_qte['Nourriture']*100/dispo_alim_qte['Disponibilité intérieure'],2)
dispo_alim_qte.head()


# distribution alimentaire totale
dispo_alim_graph = dispo_alim_qte[['Aliments pour animaux', 'Autres Utilisations', 'Nourriture', 'Pertes', 'Semences', 'Traitement']]
dispo_alim_graph = dispo_alim_graph.melt(value_vars = ['Aliments pour animaux', 'Autres Utilisations', 'Nourriture', 'Pertes', 'Semences', 'Traitement'])
dispo_alim_graph = dispo_alim_graph.groupby('variable')['value'].sum().reset_index()
dispo_alim_graph.head(6)

# visualisation
plt.figure(figsize =(7,7))
plt.pie(x = dispo_alim_graph['value'], autopct = '%.2f%%', pctdistance = 1.16,
        wedgeprops={'linewidth': 1.0,'edgecolor':'black'}, textprops={'fontsize': 12})
plt.title("Distribution de la disponibilité intérieure en 2013", fontsize = 10, fontweight = 'bold')
plt.legend(labels=dispo_alim_graph['variable'], loc='upper center',
           bbox_to_anchor=(0.5, -0.0), ncol=2, fontsize = 12)
plt.show()

# Graphique des disponibilités intérieures de la catégorie céréales en 2013

cer_prop = [33.0, 39.07, 27.93]
cer_label = ['Pourcentage alimentation animale', 'Pourcentage alimentation humaine', 'Autres']
plt.figure(figsize = (7,7))
plt.pie(cer_prop, labels = cer_label, autopct = '%.2f%%', pctdistance = 0.76,
        wedgeprops={'linewidth': 1.0,'edgecolor':'black'}, textprops={'fontsize': 8})
plt.title("Utilisation des disponibilités intérieures de la catégorie céréales en 2013", fontweight = 'bold', fontsize = 8)
plt.show()


# Distribution de la disponibilité intérieure du manioc \n en Thailande en 2013
# Création d'une table plus lisible à lire avec les infos dont on a besoin
dispo_alim_qteth = manioc.drop(columns=['Disponibilité alimentaire (Kcal/personne/jour)','Disponibilité alimentaire en quantité (kg/personne/an)','Disponibilité de matière grasse en quantité (g/personne/jour)','Disponibilité de protéines en quantité (g/personne/jour)'])

# Ajout des colonnes pourcentage
dispo_alim_qteth['Pourcentage alimentation animale'] = round(
    dispo_alim_qteth['Aliments pour animaux'] * 100 / dispo_alim_qteth['Disponibilité intérieure'], 2)
dispo_alim_qteth['Pourcentage perdue'] = round(
    dispo_alim_qteth['Pertes'] * 100 / dispo_alim_qteth['Disponibilité intérieure'], 2)
dispo_alim_qteth['Pourcentage alimentation humaine'] = round(
    dispo_alim_qteth['Nourriture'] * 100 / dispo_alim_qteth['Disponibilité intérieure'], 2)


# Combinaison des colonnes Semences + Traitement + Autres Utilisations
dispo_alim_qteth['Pourcentage Semences/Traitement/Autres'] = round(
    (dispo_alim_qteth['Semences'] + dispo_alim_qteth['Traitement'] + dispo_alim_qteth['Autres Utilisations'])
    * 100 / dispo_alim_qteth['Disponibilité intérieure'], 2)

# Préparation pour le graphique
dispo_alim_graph = dispo_alim_qteth[['Pourcentage alimentation animale',
                                     'Pourcentage perdue',
                                     'Pourcentage alimentation humaine',
                                     'Pourcentage Semences/Traitement/Autres']]

dispo_alim_graph = dispo_alim_graph.melt(value_vars=[
    'Pourcentage alimentation animale',
    'Pourcentage perdue',
    'Pourcentage alimentation humaine',
    'Pourcentage Semences/Traitement/Autres'])

dispo_alim_graph = dispo_alim_graph.groupby('variable')['value'].sum().reset_index()



# Pie chart
plt.figure(figsize=(7,7))
plt.pie(
    x=dispo_alim_graph['value'],
    autopct='%.2f%%',
    pctdistance=1.16,
    wedgeprops={'linewidth':1.0, 'edgecolor':'black'},
    textprops={'fontsize':12}
)
plt.title("Distribution de la disponibilité intérieure du manioc \n en Thailande en 2013", fontsize=10, fontweight='bold')
plt.legend(
    labels=dispo_alim_graph['variable'],
    loc='upper center',
    bbox_to_anchor=(0.5, -0.0),
    ncol=2,
    fontsize=8
)
plt.show()


# Proportion d'exportation de manioc par rapport à sa production en Thaïlande en 2013 (%)


plt.figure(figsize = (7,7))
plt.bar(data_graph, 100, color = 'skyblue', edgecolor='black')
plt.bar(data_graph, manioc_exporte, color = 'orangered', label = "Exportation de manioc", edgecolor='black')
plt.legend(loc="lower left",bbox_to_anchor=(0.3, -0.1))
plt.title("Proportion d'exportation de manioc par rapport à sa production en Thaïlande en 2013 (%)", fontsize = 15, fontweight = 'bold')
plt.show()


# Pays pour lesquels la sous-alimentation est la plus forte en 2017


y=proportion_par_pays[['Pays', 'Proportion personnes sous-alimentées']].sort_values('Proportion personnes sous-alimentées', ascending = False).head(10)
plt.figure(figsize = (10,7))
sns.barplot(y = y['Proportion personnes sous-alimentées'], x = y['Pays'], palette = 'deep')
plt.ylabel('Taux de sous nutrition (%)')
plt.xticks(rotation = 90)
plt.title("Pays pour lesquels la sous-alimentation est la plus forte en 2017", fontweight = 'bold', fontsize = 8)
plt.show()











