# -*- coding: utf-8 -*-
"""
Created on Sat Nov 16 12:28:56 2024

@author: goten
"""
#%%
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

path = os.getcwd()
folder = os.listdir(path)

"""data1 = pd.read_excel(folder[0]) #2021
data2 = pd.read_excel(folder[1]) #2022
data3 = pd.read_excel(folder[2]) #2023"""

data1 = pd.read_excel('/Users/adrianlopeziglesias/Documents/Tec/Quinto Semestre/Métodos Multivariados/Causa segun sexo y grupos de edad/25.2_2021.xlsx') #2021
data2 = pd.read_excel('/Users/adrianlopeziglesias/Documents/Tec/Quinto Semestre/Métodos Multivariados/Causa segun sexo y grupos de edad/26.2_2022.xlsx') #2022
data3 = pd.read_excel('/Users/adrianlopeziglesias/Documents/Tec/Quinto Semestre/Métodos Multivariados/Causa segun sexo y grupos de edad/26.2_2023.xlsx') #2023

rows_to_drop = [0,1,2,3,4,5,6]
dt = [data1, data2, data3]
for i in range(3):
    n,p = dt[i].shape
    dt[i] = dt[i].drop([n-1])
    dt[i] = dt[i].drop(rows_to_drop)
    dt[i] = dt[i].reset_index(drop=True)
    
data1 = dt[0]
data2 = dt[1]
data3 = dt[2]
#%%
#RENOMBRA LAS COLUMNAS Y QUITA LAS FILAS CON NAN
n,p = data1.shape
for i in range(3):
    current_df = dt[i]
    new_columns = []
    for j in range(p):
        name = current_df.loc[0][j]
        #print(name)
        if isinstance(name, str):
            current_df.loc[0][j] = name
            new_columns.append(name)
        elif isinstance(name, float):
            new_columns.append(new_columns[-1])
            current_df.loc[0][j] = new_columns[-1]
    
    current_df.columns = new_columns

      
#%%#Arreglo de días a años NECESARIO NO LO SÉ
c = data1.columns  
cambios = ["Hombre", "Mujer", "Total"]
n,p = data1.shape

for i in range(3):
    current_dt = dt[i]
    n,p = dt[i].shape
  #  print(current_dt)
    for j in range(p):
        name = current_dt.loc[1][j]
        #print(name)
        if "_x000D_\n" in name :
            name = name.replace("_x000D_\n"," ")
            current_dt.loc[1][j]  = name
        elif "\n" in name:
           name = name.replace("\n"," ")
           current_dt.loc[1][j]  = name 
     

#%%
cambios_ = ["Código", "Descripción"]; se_quedan = ["Hombre", "Mujer", "Total"]

for i in range(3):
    current_df = dt[i]
    c = current_df.columns
    new_columns = []
   # print(i)
    for j in range(p):
        name = current_df.iloc[0,j]
        #print(name)
        if name == "Lista Mexicana" or name == "CIE-10":
            name = name + " " + current_df.iloc[1,j]
            new_columns.append(name)
           # print(name)
        elif name in se_quedan:
           # print(current_df.iloc[1,j])
            name = name + " " + current_df.iloc[1,j]

            new_columns.append(name)
            
    current_df.columns = new_columns

del current_df
#%%    
for i in range(3):
    dt[i] = dt[i].drop([0,1])
    dt[i] = dt[i].reset_index(drop=True)
    
data1 = dt[0]
data2 = dt[1]
data3 = dt[2]

del i 
             
#%%
totales = []
for i in range(3):
    t = dt[i].loc[0]
    totales.append(t)
 
   
for i in range(3):
    dt[i] = dt[i].drop([0])
    dt[i] = dt[i].reset_index(drop=True)
    
data1 = dt[0]
data2 = dt[1]
data3 = dt[2]
#%%
del i       
hombres_sum = []
mujeres_sum=[]
for i in range(3):
    c = dt[i].columns
    current_dt = dt[i]
    h = []
    m = []
    for j in c:
        if "Hombre" in j: 
            if "Total" in j:
                continue
            else:
                h.append(j)
        elif "Mujer" in j:
          
            if "Total" in j:
                continue
            else:
                m.append(j)
            
                
    hombres_data =  current_dt[h]
    hombres_sum.append(hombres_data.sum())
    mujeres_data =  current_dt[m]
    mujeres_sum.append(mujeres_data.sum())

# Extraer las columnas correspondientes a "Hombre"
#hombre_data = data1[hombres]  # Si los valores están en la primera fila
#suma_hombres = hombre_data.sum()
#%%
bar_width = 0.25
index = range(len(hombres_sum[0]))

plt.figure()
# Graficar las barras para cada dataset con desplazamiento en el eje X
plt.bar(index, hombres_sum[0].values, width=bar_width, label='2021', color='darkorange', align='center')
plt.bar([i + bar_width for i in index], hombres_sum[1].values, width=bar_width, label='2022', color='forestgreen', align='center')
plt.bar([i + 2 * bar_width for i in index], hombres_sum[2].values, width=bar_width, label='2023', color='mediumpurple', align='center')


# Añadir etiquetas y título
plt.xlabel('Grupo de Edad')
plt.ylabel('Hombres')
plt.title('Morbilidad en Hombres por Grupo de Edad')

# Añadir una leyenda
plt.legend()

# Ajustar las etiquetas en el eje X
plt.xticks([i-.05 for i in index], hombres_sum[0].index, rotation=45)

# Ajustar el diseño para que todo se vea bien
plt.tight_layout()

# Mostrar el gráfico
plt.show()
#%%      
# Establecer la posición de las barras en el eje X
bar_width = 0.25
index = range(len(mujeres_sum[0]))

plt.figure()
# Graficar las barras para cada dataset con desplazamiento en el eje X
plt.bar(index, mujeres_sum[0].values, width=bar_width, label='2021', color='darkorange', align='center')
plt.bar([i + bar_width for i in index], mujeres_sum[1].values, width=bar_width, label='2022', color='forestgreen', align='center')
plt.bar([i + 2 * bar_width for i in index], mujeres_sum[2].values, width=bar_width, label='2023', color='mediumpurple', align='center')


# Añadir etiquetas y título
plt.xlabel('Grupo de Edad')
plt.ylabel('Mujeres')
plt.title('Morbilidad en Mujeres por Grupo de Edad')

# Añadir una leyenda
plt.legend()

# Ajustar las etiquetas en el eje X
plt.xticks([i-.05 for i in index], mujeres_sum[0].index, rotation=45)

# Ajustar el diseño para que todo se vea bien
plt.tight_layout()

# Mostrar el gráfico
plt.show()
        
#%%
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

#%%
# Convertir las listas de hombres_sum y mujeres_sum a DataFrames
hombres_totales = pd.DataFrame(hombres_sum).T
mujeres_totales = pd.DataFrame(mujeres_sum).T

# Renombrar las columnas
hombres_totales.columns = ['Hombres_2021', 'Hombres_2022', 'Hombres_2023']
mujeres_totales.columns = ['Mujeres_2021', 'Mujeres_2022', 'Mujeres_2023']

#%%
# Unificar hombres y mujeres en un solo DataFrame
cluster_data = pd.concat([hombres_totales, mujeres_totales], axis=1)

# Llenar NaNs con ceros
cluster_data_cleaned = cluster_data.fillna(0)

# Verificar que no existan NaN
print(cluster_data_cleaned.isnull().sum())

print(cluster_data_cleaned)
print(cluster_data_cleaned.info())

#%%
# Normalizar los datos
scaler = StandardScaler()
cluster_data_scaled = scaler.fit_transform(cluster_data_cleaned)

#%%
# Determinar el número óptimo de clusters (Método del codo)
inertia = []
k_range = range(1, 10)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(cluster_data_scaled)
    inertia.append(kmeans.inertia_)

# Graficar la inercia para el método del codo
plt.figure()
plt.plot(k_range, inertia, marker='o', linestyle='-', color='b')
plt.xlabel('Número de clusters (k)')
plt.ylabel('Inercia')
plt.title('Método del codo para determinar k')
plt.xticks(k_range)
plt.grid()
plt.show()

#%%
# Seleccionar un número de clusters k=3
optimal_k = 3
kmeans = KMeans(n_clusters=optimal_k, random_state=42)
clusters = kmeans.fit_predict(cluster_data_scaled)

# Añadir los clusters al DataFrame original
cluster_data['Cluster'] = clusters

# Visualización con PCA
pca = PCA(n_components=2)
pca_data = pca.fit_transform(cluster_data_scaled)

plt.figure(figsize=(8, 6))
for cluster in range(optimal_k):
    plt.scatter(
        pca_data[clusters == cluster, 0],
        pca_data[clusters == cluster, 1],
        label=f'Cluster {cluster}',
        alpha=0.7
    )

plt.xlabel('PCA Componente 1')
plt.ylabel('PCA Componente 2')
plt.title('Visualización de clusters con PCA')
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

# %%
print(cluster_data.to_string())
# %%
data3.head()
# %%
df = data3.drop(['CIE-10 Código', 'CIE-10 Descripción','Lista Mexicana Descripción','Hombre 0 a 27 días',
                 'Hombre 28 a 364 días','Hombre 1 a 4 años','Hombre 5 a 14 años',
                 'Hombre 15 a 17 años','Hombre 18 a 39 años','Hombre Total','Mujer 0 a 27 días',
                 'Mujer 28 a 364 días','Mujer 1 a 4 años','Mujer 5 a 14 años','Mujer 15 a 17 años',
                 'Mujer Total','Total 0 a 27 días','Total 28 a 364 días','Total 1 a 4 años',
                 'Total 5 a 14 años','Total 15 a 17 años','Total 18 a 39 años','Total 40 a 64 años',
                 'Total 65 años y más','Total Total'], axis=1)
df.head()
# %%
# Agrupar el DataFrame por la columna 'Lista Mexicana Código' y sumar las demás columnas
df_summed = df.groupby('Lista Mexicana Código', as_index=False).sum()
df_summed.head()
# %%
# Crear la columna 'Total Hombre Nueva' sumando las columnas 'Hombre 40 a 64 años' y 'Hombre 65 años y más'
df_summed['Total Hombre Nueva'] = df_summed['Hombre 40 a 64 años'] + df_summed['Hombre 65 años y más']

# Crear la columna 'Total Mujer Nueva' sumando las columnas 'Mujer 18 a 39 años', 'Mujer 40 a 64 años' y 'Mujer 65 años y más'
df_summed['Total Mujer Nueva'] = (
    df_summed['Mujer 18 a 39 años'] +
    df_summed['Mujer 40 a 64 años'] +
    df_summed['Mujer 65 años y más']
)
df_summed.head()
# %%
from sklearn.preprocessing import StandardScaler

#%%
X = df_summed[['Hombre 40 a 64 años', 'Hombre 65 años y más', 'Mujer 18 a 39 años', 'Mujer 40 a 64 años', 'Mujer 65 años y más']]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
# %%
from factor_analyzer import FactorAnalyzer

# Selección del número de factores
fa = FactorAnalyzer(n_factors=2, rotation="varimax")
fa.fit(X_scaled)

# Extraer cargas factoriales
cargas_factoriales = fa.loadings_
print(cargas_factoriales)
# %%
import seaborn as sns

# Visualización
sns.heatmap(cargas_factoriales, annot=True, cmap='coolwarm')
plt.title("Cargas Factoriales Varimax")
plt.xlabel("Factores")
plt.ylabel("Variables")
plt.show()

#%%
df_clusters = df_summed.copy()
columnas = ['Hombre 40 a 64 años', 'Hombre 65 años y más', 'Mujer 18 a 39 años', 'Mujer 40 a 64 años', 'Mujer 65 años y más']
scaler = StandardScaler()
datos_normalizados = scaler.fit_transform(df_clusters[columnas])

# Entrenar el modelo
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(datos_normalizados)

# Agregar los resultados al DataFrame original
df_clusters['Cluster'] = kmeans.labels_

# Conteo de enfermedades por clúster
conteo_clusters = df_clusters['Cluster'].value_counts()

# Graficar
plt.bar(conteo_clusters.index, conteo_clusters.values, color='skyblue')
plt.xlabel('Clúster')
plt.ylabel('Número de enfermedades')
plt.title('Número de enfermedades por clúster')
plt.show()

#%%
# Calcular promedios por clúster
promedios_por_cluster = df_clusters.groupby('Cluster')[['Hombre 40 a 64 años', 'Hombre 65 años y más',
                                               'Mujer 18 a 39 años', 'Mujer 40 a 64 años',
                                               'Mujer 65 años y más']].mean()

# Graficar
promedios_por_cluster.T.plot(kind='bar', figsize=(10, 6))
plt.xlabel('Grupo Demográfico')
plt.ylabel('Promedio de prevalencia')
plt.title('Promedio de prevalencia por clúster')
plt.legend(title='Clúster')
plt.show()
# %%
# Lista de enfermedades por clúster
enfermedades_por_cluster = df_clusters.groupby('Cluster')['Lista Mexicana Código'].apply(list)

# Mostrar enfermedades por clúster
for cluster, enfermedades in enfermedades_por_cluster.items():
    print(f"Clúster {cluster}:")
    print(enfermedades)