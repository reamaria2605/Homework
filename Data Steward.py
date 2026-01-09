import numpy as np ## installiert mit pip install numpy
import matplotlib.pyplot as plt ## installiert mit pip install matplotlib
import pandas as pd ## installiert mit pip install pandas


### Import des Excel-Sheets mit den Ertragsdaten von Weizen, der unter Trockenstress (Treat = 1) und Kontrollbedingungen (Treat = 2) angebaut wurde

ros_data = pd.read_excel(r"D:\AAAktuelles\Phenotyping\Python_Projects\Data Steward\DS_ROS.xlsx")
print(ros_data)

Treat = ros_data["Treat"]   
Ertrag = ros_data["Ertrag"]     

### Einteilung des Datensatz in zwei Gruppen: Trockenstress (Treat = 1) und Kontrolle (Treat = 2)
ertrag_t1 = Ertrag[Treat == 1]
ertrag_t2 = Ertrag[Treat == 2]

### Boxplot zur Visualisierung der Ertragsverteilung in den beiden Treatments

plt.boxplot([ertrag_t1, ertrag_t2], labels=["Trockenstress", "Kontrolle"])
plt.ylabel("Ertrag (g)")
plt.ylim(0,200)
plt.title("Ertrag nach Treatment")
plt.show()

### weitere Möglichkeit
## ros_data.boxplot(column="Ertrag", by="Treat")
## plt.xlabel("Treatment")
## plt.ylabel("Ertrag")
## plt.title("Ertrag nach Treatment")
## plt.show()

#### DECISION: Was macht Trockenstress mit dem Ertrag?

ertrag_t1 = Ertrag[Treat == 1]
ertrag_t2 = Ertrag[Treat == 2]

### Mittelwerte berechnen
mean_t1 = np.mean(ertrag_t1)
mean_t2 = np.mean(ertrag_t2)
print(mean_t1)
print(mean_t2)


if mean_t1 == mean_t2:
    print("Trockenstress hat keinen Einfluss auf den Ertrag.")
elif mean_t1 > mean_t2:
    print("Trockenstress erhöht den Ertrag.")
elif mean_t1 < mean_t2:
    print("Trockenstress verringert den Ertrag.")
else:
    print("Fehler bei der Entscheidungsfindung.")

#### LOOP zum Datenzählen: Wie viele Messungen sind in jedem Treatment (Trockenstress vs. Kontrolle) durchgeführt worden?

count_t1 = 0
count_t2 = 0

for i in ros_data["Treat"]:
    if i == 1:
        count_t1 += 1
    elif i == 2:
        count_t2 += 1

print("Trockenstress:", count_t1)
print("Kontrolle:", count_t2)

### FUNCTION with INTERFACE

def ertragsvergleich(mean_t1, mean_t2):
    return mean_t2-mean_t1

print("Der durchschnittliche Ertragsunteschied zwischen Kontrolle und Trockenstress beträgt:", ertragsvergleich(mean_t1, mean_t2), "g")

### ARRAY
### in Liste1 sind die Ertäge der Sorte Record bei Trockenstress, in liste 2 jene bei Kontrollbedingungen
liste1 = [69, 70, 87.9]
liste2 = [130.4, 112, 146.9]

print(liste1)
print(liste2)   

### Der Array zeigt die Differenz der Einzelertragsmessungen 

array1 = np.array(liste1)
array2 = np.array(liste2)
array3 = array2 - array1
print (array3)