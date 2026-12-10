import matplotlib.pyplot as plt
import numpy as np

fichier1= open("MLI_ma_0p95_mf_11_1T_50Hz.txt", "r")
contenu1 = fichier1.read()
fichier1.close()
lignes1 = contenu1.split("\n")
L1=[]
L2=[]
L3=[]
for lignes in lignes1:
    a=lignes.split()
    if not a: 
        continue
    L1.append(float(a[0]))
    L2.append(float(a[1]))
    L3.append(float(a[2]))


fichier2= open("MLI_ma_0p95_mf_251_1T_50Hz.txt", "r")
contenu2 = fichier2.read()
fichier2.close()
lignes2 = contenu2.split("\n")
L4=[]
L5=[]
L6=[]
for lignes in lignes2:
    a=lignes.split()
    if not a: 
        continue
    L4.append(float(a[0]))
    L5.append(float(a[1]))
    L6.append(float(a[2]))


#premieres mesures : 1T 50 Hz ma = 0.95
# mf=[
#     11, 21, 31, 51, 71, 91, 111, 131, 141, 151, 181, 201, 231, 251,301]

# sinus=[
#     29.9, 30.5, 30.1, 30.4, 30.4, 30.2, 30,
#     30.2, 30.3, 30.1, 29.58, 30.05, 30.03, 30.07,30.08
# ]
# mli=[
#     46.7376, 42.8653, 40.2073, 38.4016, 37.3624, 36.2334, 35.7478,
#     35.4988, 35.0526, 34.6519, 34.2773, 33.9913, 33.7465, 33.9092,33.7
# ]


#deuxiemes mesures : 1T 50Hz ma = 0.8

# mf = [
# 11,51,101,151,201,251
# ]
# sinus = [
# 30.12,30.16,30.03,29.94,30.02,30.18
# ]
# mli = [
# 56,42.75,39.65,38.17,37.31,36.71
# ]


#troisiemes mesures : 1T 50Hz ma = 0.65

mf = [
11,51,101,151,201,251
]
sinus = [
30.7,30.14,30.17,30.08,30.19,30.17
]
mli = [
73.36,52.138,46.56,44.14,42.49,41.44
]


moy_sinus = sum(sinus) / len(sinus)

ecart_type_sinus = np.sqrt(np.sum([(x - moy_sinus)**2 for x in sinus]) / len(sinus))

erreur_sinus = ecart_type_sinus

plt.scatter(mf, sinus, s=15,label='pertes sinus', color='blue') 
plt.errorbar (mf , sinus , yerr =erreur_sinus, ecolor = "#020103" , capsize = 4 , elinewidth =2 , capthick = 2 , fmt = "none" )
plt.scatter(mf, mli, s=15,label='pertes MLI', color='red')
plt.errorbar (mf , mli , yerr =erreur_sinus, ecolor = "#020103" , capsize = 4 , elinewidth =2 , capthick = 2 , fmt = "none" )
plt.axhline(y=moy_sinus, color='blue', linestyle='--', label='moyenne sinus')
plt.title('Perte en fonction du rapport de modulation')
plt.xlabel('Rapport de modulation (s.u.)')
plt.ylabel('Energie massique perdue par cycle (mJ/kg)')
plt.grid()
plt.legend()
plt.show()


# plt.scatter(L1,L2,s=5)
# plt.grid()
# plt.xlabel('H (mA/m)')
# plt.ylabel('B (T)')
# plt.title('Hystérésis B(H) avec découpage MLI')
# plt.show()



# plt.scatter(L4,L5,s=5)
# plt.grid()
# plt.xlabel('H (mA/m)')
# plt.ylabel('B (T)')
# plt.title('Hystérésis B(H) avec découpage MLI')
# plt.show()



