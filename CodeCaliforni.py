---
title: "Untitled"
author: "FOFANA Amadou"
date: "2025-10-13"
output: word_document
---

from sklearn.datasets import fetch_california_housing
california_housing = fetch_california_housing(as_frame=True)
df = california_housing.frame

# 2. Donnée manquante doublon (missingo)

# 3. Présenter et contextualiser les données
# Source des données, période d’étude considérée, unité des variables, qui a créé les données
Les données proviennent du jeu de données “California Housing” disponible dans la bibliothèque scikit-learn (fetch_california_housing). Elles ont été initialement publiées dans le cadre du recensement de 1990 par le U.S. Census Bureau. Ce jeu de données vise à prédire la valeur médiane des logements dans différents districts de Californie, en fonction de caractéristiques socio-démographiques et géographiques. Le jeu de données a été construit et préparé par l’équipe de Pace and Barry (1997), puis intégré à la bibliothèque scikit-learn pour des usages pédagogiques et de recherche.

# 4. Qualité des données
Nombre d’observations : 20 640, Type de variables : toutes quantitatives continues et aucune donnée manquante (les valeurs sont complètes dans fetch_california_housing). Les données ont été collectées à l’échelle de districts, donc elles sont des agrégations statistiques : il n’y a pas de données individuelles. Certaines variables comme Latitude et Longitude ne doivent pas être utilisées directement comme prédicteurs dans les modèles de régression, car elles représentent la position géographique et peuvent biaiser le modèle spatialement. Forte asymétrie positive pour les variables Population et AveOccup, indiquant la présence de valeurs extrêmes (districts très peuplés). Les variables MedInc et MedHouseVal montrent une corrélation positive élevée : plus le revenu médian augmente, plus la valeur médiane du logement est élevée.

#-------- Donnée manquante doublon (missingo) missingo------------

# 5. Explorer des données (graphiques ou tableaux avec commentaires)
# I-Descripteurs statistiques
import pandas as pd
df_filtre = df.drop(columns=["Latitude", "Longitude"])
stats_df = pd.DataFrame({
    "Moyenne": df_filtre.mean(numeric_only=True),
    "Médiane": df_filtre.median(numeric_only=True),
    "Écart-type": df_filtre.std(numeric_only=True),
    "Skewness": df_filtre.skew(numeric_only=True),
    "Kurtosis": df_filtre.kurtosis(numeric_only=True)
})
stats_df = stats_df.round(3)
print(stats_df)

# II-Visualisation
import matplotlib.pyplot as plt
plt.figure(figsize=(14, 10))
df.hist(figsize=(14, 10), bins=30, color='skyblue', edgecolor='black')
plt.tight_layout()
plt.show()

# Graphique à barres verticales
import numpy as np
import seaborn as sns
df['MedHouseVal_USD'] = df['MedHouseVal'] * 100000
house_value_bins = pd.cut(
    x=df['MedHouseVal_USD'],
    bins=[-np.inf, 100000, 200000, 300000, 400000, 500000, 600000, np.inf],
    labels=['<100k', '100k-200k', '200k-300k', '300k-400k', '400k-500k', '500k-600k', '>600k']
)
plt.figure(figsize=(15,6))
sns.countplot(x=house_value_bins, palette="viridis")  # palette colorée
plt.title('Nombre de logements par tranche de prix', fontsize=14)
plt.xlabel('Tranche de prix (USD)', fontsize=12)
plt.ylabel('Nombre de logements', fontsize=12)
plt.show()

# III-Dataviz visualisation de la série sous des formes originales (radial line graph ou autre)
import seaborn as sns
plt.figure(figsize=(15, 8))
sns.heatmap(df_filtre.corr(), annot=True)
plt.title("Corrélations des variables du California Housing", fontsize=12)
plt.show()

# Relation entre MedHouseVal et les variables explicatives
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

variables_explicatives = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms',
                          'Population', 'AveOccup', 'Longitude', 'Latitude']
target = 'MedHouseVal'

# Melt
df_long = df.melt(
    id_vars=[target],
    value_vars=variables_explicatives,
    var_name='Variable',
    value_name='Valeur'
)

# --- 1. Calcul du R² pour chaque variable ---
r2_dict = {}
for var in variables_explicatives:
    X = df[[var]].values
    y = df[target].values
    model = LinearRegression().fit(X, y)
    r2_dict[var] = model.score(X, y)

# --- 2. Plot ---
g = sns.relplot(
    x="Valeur",
    y=target,
    col="Variable",
    col_wrap=3,
    data=df_long,
    kind="scatter",
    alpha=0.5,
    height=4,
    aspect=1,
    color="#F27F55",
    facet_kws={'sharex': False, 'sharey': False}
)

# --- 3. Ajout du R² dans chaque subplot ---
for ax in g.axes.flatten():
    var = ax.get_title().replace("Variable = ", "")
    r2 = r2_dict[var]
    ax.text(
        0.05, 0.95,
        f"R² = {r2:.3f}",
        transform=ax.transAxes,
        fontsize=10,
        verticalalignment='top',
        bbox=dict(boxstyle="round,pad=0.3", fc="white", alpha=0.7)
    )
# Titre global
plt.subplots_adjust(top=0.9)
g.fig.suptitle("Relation entre MedHouseVal(exprimée en USD) et les variables explicatives")

plt.show()


# 6. Détection d’anomalies
# A la suite de la détection d’anomalie, vous déciderez de modifier ou non votre jeu de de donnes
from sklearn.cluster import KMeans
import plotly.express as px
from sklearn.preprocessing import MinMaxScaler
import numpy as np
df_numeric = df_filtre.select_dtypes(include=['float64', 'int64'])
scaler = MinMaxScaler()
df_scaled = pd.DataFrame(scaler.fit_transform(df_numeric), columns=df_numeric.columns)
# KMeans avec 1 cluster
kmeans = KMeans(n_clusters=1, random_state=42)
kmeans.fit(df_scaled)
center = kmeans.cluster_centers_[0]
# Calculer les distances euclidiennes au centre
distance = np.sqrt(((df_scaled - center)**2).sum(axis=1))

outlier_index = distance.sort_values(ascending=False).head(5).index

# Ajouter distance au dataframe pour le graphique
df_plot = df_numeric.copy()
df_plot['Distance'] = distance.values
df_plot['Index'] = df_plot.index


df_plot['Anomalies'] = df_plot.index.isin(outlier_index)

# Graphique interactif
fig = px.scatter(df_plot, x='Index', y='Distance', color='Anomalies',
                 hover_data=df_numeric.columns,
                 title="Détection interactive d'anomalies avec KMeans (California Housing)",
                 labels={'Distance':'Distance euclidienne au centre', 'Index':'Index des observations'},
                 color_discrete_map={True:'red', False:'blue'})
fig.write_html("D:/BUT3 - R5.02 - Data Mining/Anomalies.html")
#fig.show()

# 7. Estimation avec l’algorithme bootstrap.
# Utiliser l’algorithme bootstrap pour produire des intervalles de confiance sur des paramètres de votre choix
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from scipy.stats import bootstrap

# nuage de point de MedHouseVal et tu trace l'intervalle de confiance
variables = ['MedHouseVal']
results = []
for var in variables:
    values = df_filtre[var].values
    mean_ci = bootstrap((values,), np.mean, confidence_level=0.95, random_state=42, method='percentile')
    median_ci = bootstrap((values,), np.median, confidence_level=0.95, random_state=42, method='percentile')
    results.append({
        'Variable': var,
        'Moyenne réelle': round(np.mean(values), 3),
        'IC 95% Moyenne (bas)': round(mean_ci.confidence_interval.low, 3),
        'IC 95% Moyenne (haut)': round(mean_ci.confidence_interval.high, 3),
        'Médiane réelle': round(np.median(values), 3),
        'IC 95% Médiane (bas)': round(median_ci.confidence_interval.low, 3),
        'IC 95% Médiane (haut)': round(median_ci.confidence_interval.high, 3)
    })
table_bootstrap = pd.DataFrame(results)
print("\n=== Intervalles de confiance Bootstrap (95%) ===\n")
print(table_bootstrap)

# Graphique bootsrap
stats = df['MedHouseVal']
alpha = 0.95
p = ((1.0-alpha)/2.0) * 100
lower = np.percentile(stats, p)
p = (alpha+((1.0-alpha)/2.0)) * 100
upper = np.percentile(stats, p)
print('%.1f confidence interval %.1f%% and %.1f%%' % (alpha*100, lower*100, upper*100))


stats = df['MedHouseVal']
sns.histplot(stats, color="olive", kde=True,)
plt.axvline(np.mean(stats), color='k', linestyle='dashed',
linewidth=1,label='Moyenne')
plt.axvline(x=lower, color="red",label='BorneInf')
plt.axvline(x=upper, color="red",label='BorneSup')
plt.xlabel('',fontsize='medium')
plt.legend()
plt.show()

# Autre réprésentation / Moyenne boostrap et vraie moyenne


# 8. Penser un problème de régression ou classification
# i. Si trop de prédicteurs, utiliser un algorithme ou une procédure pour choisir les prédicteurs les plus importants/logiques
# Nous avons choisir l'aglorithme RandomForestRegressor,On peut garder les variables qui cumulent 80–90 % de l’importance totale, on a donc 'MedInc', 'AveOccup', 'AveRooms'et  'HouseAge'
from sklearn.ensemble import RandomForestRegressor
# Variables explicatives et cible
X = df_scaled.drop(columns=['MedHouseVal'])
y = df_scaled['MedHouseVal']
model = RandomForestRegressor(random_state=42)
model.fit(X, y)
importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print(importances)

# ii. Construire plusieurs modèles (issus d’algorithmes différents).  (au minimum 5)
X = df_scaled[['MedInc', 'AveOccup', 'AveRooms', 'HouseAge']]
y = df_scaled['MedHouseVal']

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)


from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

# Liste des modèles à comparer
models = {
    "Régression Linéaire": LinearRegression(),
    "Arbre de Décision": DecisionTreeRegressor(random_state=42),
    "Forêt Aléatoire": RandomForestRegressor(random_state=42),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42),
    "K plus proches voisins": KNeighborsRegressor()
}

# Comparaison des performances
results = []

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    results.append([name, round(r2, 3), round(rmse, 3), round(mae, 3)])


# iii. Les comparer avec une ou plusieurs métriques

results_df = pd.DataFrame(results, columns=["Modèle", "R²", "RMSE", "MAE"]).sort_values(by="R²", ascending=False)
print(results_df)

Commentaire :
R² (coefficient de détermination) : mesure la proportion de la variance expliquée par le modèle. Plus il est proche de 1, mieux le modèle explique les données. Le Gradient Boosting est le meilleur avec R² = 0.664.
RMSE (Root Mean Squared Error) : racine de l’erreur quadratique moyenne. Plus il est petit, plus la prédiction est précise. Le Gradient Boosting a la plus petite erreur (0.664).
MAE (Mean Absolute Error) : erreur absolue moyenne. Mesure l’écart moyen entre les valeurs prédites et réelles. Le Gradient Boosting obtient aussi la plus petite valeur (0.479).

# Met diagramme en barre pour chaque modèle
import numpy as np
import matplotlib.pyplot as plt
# Extraire les données
models = results_df["Modèle"].tolist()
rmse = results_df["RMSE"].tolist()
mae = results_df["MAE"].tolist()
r2 = results_df["R²"].tolist()
# Nombre de modèles et largeur des barres
n = len(models)
bar_width = 0.22
# Position des groupes sur l’axe X
x = np.arange(n)
plt.figure(figsize=(14, 6))
# Barres pour chaque métrique
plt.bar(x - bar_width, rmse, width=bar_width, label="RMSE", alpha=0.8)
plt.bar(x, mae, width=bar_width, label="MAE", alpha=0.8)
plt.bar(x + bar_width, r2, width=bar_width, label="R²", alpha=0.8)

# Titres et labels
plt.title("Comparaison des modèles : RMSE, MAE et R²", fontsize=16)
plt.xlabel("Modèle", fontsize=12)
plt.ylabel("Valeur de la métrique", fontsize=12)
plt.xticks(x, models, rotation=45, ha="right")

plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Affichage des valeurs au-dessus des barres
for i in range(n):
    plt.text(x[i] - bar_width, rmse[i] + 0.01, round(rmse[i], 3), ha='center', fontsize=9)
    plt.text(x[i], mae[i] + 0.01, round(mae[i], 3), ha='center', fontsize=9)
    plt.text(x[i] + bar_width, r2[i] + 0.01, round(r2[i], 3), ha='center', fontsize=9)

plt.tight_layout()
plt.show()



# iv. Choisir le meilleur type de modèle
#Le modèle Gradient Boosting présente les meilleures performances globales selon les trois métriques (R², RMSE, MAE). Il capture mieux la relation entre les variables explicatives et la variable cible (prix médian des logements)

# v. Ajuster les paramètres du modèle (fine-tuning via une procédure de type procédure de type grid search) si  nécessaire pour améliorer la précision.

from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import GradientBoostingRegressor

# Modèle de base
gbr = GradientBoostingRegressor(random_state=42)

# Grille d’hyperparamètres à tester
param_grid = {
    'n_estimators': [100, 200, 300],     # nombre d’arbres
    'learning_rate': [0.05, 0.1, 0.2],   # taux d’apprentissage
    'max_depth': [3, 4, 5],              # profondeur max des arbres
    'subsample': [0.8, 1.0],             # sous-échantillonnage
    'min_samples_split': [2, 5, 10]      # taille min de split
}

# Grid Search avec validation croisée 5 plis
grid_search = GridSearchCV(
    estimator=gbr,
    param_grid=param_grid,
    cv=2,               # 2-fold cross-validation
    scoring='r2',       # métrique d’évaluation
    n_jobs=-1,          # utiliser tous les cœurs CPU
    verbose=2
)

# Entraînement du Grid Search
grid_search.fit(X_train, y_train)


# Meilleurs paramètres et score
print("Meilleurs paramètres :", grid_search.best_params_)
print("Meilleur score (R² CV) :", grid_search.best_score_)

# vi. Faire de la prédiction sur des données qui n’auront pas servi à l’entrainement de votre modèle.
best_model = grid_search.best_estimator_

y_pred = best_model.predict(X_test)
print("R² test :", r2_score(y_test, y_pred))
print("RMSE test :", np.sqrt(mean_squared_error(y_test, y_pred)))

# Diagramme en barres : comparaison Base vs Optimisé
import matplotlib.pyplot as plt
import numpy as np

r2_base = 0.66
rmse_base = 0.14
r2_opt = 0.67
rmse_opt = 0.13

models = ["GBR Base", "GBR Optimisé"]
r2_scores = [r2_base, r2_opt]
rmse_scores = [rmse_base, rmse_opt]

x = np.arange(len(models))
bar_width = 0.35

plt.figure(figsize=(10,5))

# Barres R2
plt.bar(x - bar_width/2, r2_scores, width=bar_width, label="R²", color="skyblue")

# Barres RMSE
plt.bar(x + bar_width/2, rmse_scores, width=bar_width, label="RMSE", color="salmon")

# Labels
plt.xticks(x, models)
plt.title("Comparaison Gradient Boosting : Base vs Optimisé", fontsize=16)
plt.ylabel("Valeurs des métriques")

# Affichage des valeurs au-dessus
for i in range(len(models)):
    plt.text(x[i] - bar_width/2, r2_scores[i] + 0.01, round(r2_scores[i], 3), ha='center')
    plt.text(x[i] + bar_width/2, rmse_scores[i] + 0.01, round(rmse_scores[i], 3), ha='center')

plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()



# La carte
import plotly.express as px
import pandas as pd
df['MedHouseVal_USD'] = df['MedHouseVal'] * 100000

# Carte interactive
fig = px.scatter_mapbox(
    df,
    lat="Latitude",
    lon="Longitude",
    size="Population",  # Taille du point
    color="MedHouseVal_USD",  # Couleur selon le prix
    color_continuous_scale="Viridis",
    size_max=15,
    zoom=5,
    mapbox_style="carto-positron",  # fond de carte clair
    hover_name="MedHouseVal_USD",
    hover_data={
        "Latitude": True,
        "Longitude": True,
        "Population": True,
        "AveRooms": True,
        "HouseAge": True
    },
    title="💰 Carte interactive des prix médians des logements en Californie"
)

fig.update_layout(
    margin={"r":0, "t":40, "l":0, "b":0},
    coloraxis_colorbar=dict(
        title="Prix médian ($)"
    )
)

#fig.write_html("U:/Documents/BUT3/BUT3 - R5.02 - Data Mining/Carte_interactive_des_prix_médians.html")
#fig.show()

# L'echelle dynamique
# La flèche du nord

# Code Carte Amélioré
import plotly.express as px
import pandas as pd
from geopy.distance import geodesic

# Exemple : convertir le prix en dollars
df['MedHouseVal_USD'] = df['MedHouseVal'] * 100000

# Carte interactive
fig = px.scatter_mapbox(
    df,
    lat="Latitude",
    lon="Longitude",
    size="Population",  # Taille des points
    color="MedHouseVal_USD",  # Couleur selon prix
    color_continuous_scale="Viridis",
    size_max=15,
    zoom=5,
    mapbox_style="carto-positron",
    hover_name="MedHouseVal_USD",
    hover_data={
        "Latitude": True,
        "Longitude": True,
        "Population": True,
        "AveRooms": True,
        "HouseAge": True
    },
    title="💰 Carte interactive des prix médians des logements en Californie"
)

# ---- Flèche du nord ----
fig.add_annotation(
    x=0.95, y=0.05,  # position relative (coin inférieur droit)
    xref="paper", yref="paper",
    text="↑ N",
    showarrow=False,
    font=dict(size=16, color="black")
)

# ---- Échelle dynamique : exemple avec distances entre 2 points ----
# On prend 2 points représentatifs pour montrer la distance
coord_a = (df.Latitude.iloc[0], df.Longitude.iloc[0])
coord_b = (df.Latitude.iloc[1], df.Longitude.iloc[1])
distance_km = geodesic(coord_a, coord_b).km

fig.add_annotation(
    x=0.05, y=0.05,  # coin inférieur gauche
    xref="paper", yref="paper",
    text=f"Distance ≈ {distance_km:.1f} km entre 2 points",
    showarrow=False,
    font=dict(size=12, color="black")
)

# ---- Mise en page ----
fig.update_layout(
    margin={"r":0, "t":40, "l":0, "b":0},
    coloraxis_colorbar=dict(title="Prix médian ($)")
)

#fig.show()

fig.write_html("C:/Users/DELL/Desktop/BUT3-SAE5.03-MISE EN OEUVRE D’UN PROCESSUS DE DATAMINING/Carte_interactive.html")


# Autre Code pour la detection des anomalies
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.svm import OneClassSVM
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from mpl_toolkits.axes_grid1 import make_axes_locatable

# Variables explicatives + target inclus
X = df[['MedInc','HouseAge','AveRooms','AveBedrms','Population',
        'AveOccup','Latitude','Longitude','MedHouseVal']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA pour visualisation
pca = PCA(n_components=2)
X_vis = pca.fit_transform(X_scaled)
columns_vis = ["PC1", "PC2"]

# Grille pour visualisation OCSVM
xx, yy = np.meshgrid(
    np.linspace(X_vis[:, 0].min()-1, X_vis[:, 0].max()+1, 200),
    np.linspace(X_vis[:, 1].min()-1, X_vis[:, 1].max()+1, 200)
)
grid_vis = np.c_[xx.ravel(), yy.ravel()]

results = pd.DataFrame(index=df.index)

# ONE CLASS SVM

nu_values = [0.1, 0.05, 0.01]
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for ax, nu in zip(axes, nu_values):

    model = OneClassSVM(kernel='rbf', gamma='scale', nu=nu)
    model.fit(X_scaled)
    pred = model.predict(X_scaled)

    Z = model.decision_function(pca.inverse_transform(grid_vis))
    Z = Z.reshape(xx.shape)

    # indices normales / anomalies
    in_idx = (pred == 1)
    out_idx_all = np.where(pred == -1)[0]
    out_idx = out_idx_all[:5]  # top 5 anomalies

    # anomalies chères
    high_price_idx = df[(pred == -1) & (df["MedHouseVal"] >= 4.9)].head(5).index.values

    # contour
    ax.contourf(xx, yy, Z, levels=np.linspace(Z.min(), 0, 7),
                cmap=plt.cm.PuBu, alpha=0.6)
    ax.contour(xx, yy, Z, levels=[0], linewidths=2, colors='darkred')
    ax.contourf(xx, yy, Z, levels=[0, Z.max()],
                colors='palevioletred', alpha=0.3)

    # points
    ax.scatter(X_vis[in_idx, 0], X_vis[in_idx, 1],
               c='black', s=10, label='normal')
    #ax.scatter(X_vis[out_idx, 0], X_vis[out_idx, 1],
               #c='red', s=50, label='Top 5 anomalies')
    ax.scatter(X_vis[high_price_idx, 0], X_vis[high_price_idx, 1],
               c='red', edgecolors='black', s=50,
               label='Top 5 anomalies')

    ax.set_title(f"OneClassSVM (nu={nu})")
    ax.set_xlabel(columns_vis[0])
    ax.set_ylabel(columns_vis[1])
    ax.legend()

    results[f'is_outlier_ocsvm_nu_{nu}'] = (pred == -1).astype(int)

plt.tight_layout()
plt.show()

print("\n----- ANOMALIES CHÈRES OneClassSVM -----")
print(df.loc[df["MedHouseVal"] >= 4.9])

# ISOLATION FOREST

if_model = IsolationForest(random_state=42, contamination=0.01)
if_model.fit(X_scaled)
pred_if = if_model.predict(X_scaled)
scores_if = if_model.decision_function(X_scaled)

results['is_outlier_if'] = (pred_if == -1).astype(int)
results['if_score'] = scores_if

# top 5 anomalies IF
top5_if = np.argsort(scores_if)[:5]

# anomalies chères IF
high_price_idx_if = df[(results['is_outlier_if'] == 1) &
                       (df["MedHouseVal"] >= 4.9)].head(5).index.values

print("\n----- TOP 5 IF -----")
print(df.iloc[top5_if])

print("\n----- ANOMALIES CHÈRES IF -----")
print(df.loc[high_price_idx_if])

# Sauvegarder ---------------

df.loc[high_price_idx_if].to_csv(
    "C:/Users/DELL/Desktop/BUT3-SAE5.03-MISE EN OEUVRE D’UN PROCESSUS DE DATAMINING/tableau.csv",
    index=True,
    encoding='utf-8'
)


fig, ax = plt.subplots(1, 1, figsize=(6, 4))
ax.scatter(X_vis[:, 0], X_vis[:, 1], c='grey', s=20, label='normal')
#ax.scatter(X_vis[top5_if, 0], X_vis[top5_if, 1],
           #c='red', s=50, label='Top 5 anomalies')
ax.scatter(X_vis[high_price_idx_if, 0], X_vis[high_price_idx_if, 1],
           c='red', edgecolors='black', s=50,
           label='Top 5 anomalies')
ax.set_title("Isolation Forest — anomalies")
ax.set_xlabel(columns_vis[0])
ax.set_ylabel(columns_vis[1])
ax.legend()
plt.show()

# ------------------------------------------------------------------
# ---------------------- LOCAL OUTLIER FACTOR ----------------------
# ------------------------------------------------------------------

lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)
pred_lof = lof.fit_predict(X_scaled)

results['is_outlier_lof'] = (pred_lof == -1).astype(int)
results['lof_score'] = lof.negative_outlier_factor_

# top 5 LOF
top5_lof = np.argsort(results['lof_score'].values)[:5]

# anomalies chères LOF
high_price_idx_lof = df[(results['is_outlier_lof'] == 1) &
                        (df["MedHouseVal"] >= 4.9)].head(5).index.values

print("\n----- TOP 5 LOF -----")
print(df.iloc[top5_lof])

print("\n----- ANOMALIES CHÈRES LOF -----")
print(df.loc[high_price_idx_lof])

fig, ax = plt.subplots(1, 1, figsize=(6, 4))
ax.scatter(X_vis[pred_lof==1, 0], X_vis[pred_lof==1, 1],
           c='black', s=10, label='normal')
#ax.scatter(X_vis[top5_lof, 0], X_vis[top5_lof, 1],
           #c='red', s=50, label='Top 5 anomalies')
ax.scatter(X_vis[high_price_idx_lof, 0], X_vis[high_price_idx_lof, 1],
           c='red', edgecolors='black', s=120,
           label='Top 5 anomalies')
ax.set_title("LOF — anomalies")
ax.set_xlabel(columns_vis[0])
ax.set_ylabel(columns_vis[1])
ax.legend()
plt.show()





