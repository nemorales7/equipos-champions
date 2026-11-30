import numpy as np
import matplotlib.pyplot as plt


ARCHIVO_ENTRADA = "equiposChampions.csv"


datos_texto = np.loadtxt(
    ARCHIVO_ENTRADA,
    delimiter=",",
    skiprows=1,
    usecols=(0, 1),
    dtype=str,
    encoding="utf-8"
)


datos_num = np.loadtxt(
    ARCHIVO_ENTRADA,
    delimiter=",",
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
    encoding="utf-8"
)

equipos = datos_texto[:, 0]
paises = datos_texto[:, 1]
ganados = datos_num[:, 0]
empatados = datos_num[:, 1]
perdidos = datos_num[:, 2]
goles_favor = datos_num[:, 3]
goles_contra = datos_num[:, 4]


puntos = (ganados * 3) + (empatados * 1) + (perdidos * 0)


diferencia_goles = goles_favor - goles_contra


orden = np.lexsort((-diferencia_goles, -puntos))

equipos_ord = equipos[orden]
paises_ord = paises[orden]
datos_num_ord = datos_num[orden]
puntos_ord = puntos[orden]
dif_goles_ord = diferencia_goles[orden]


tabla_final = np.column_stack((
    equipos_ord,
    paises_ord,
    datos_num_ord,
    puntos_ord,
    dif_goles_ord
))

np.savetxt(
    "tabla_posiciones.csv",
    tabla_final,
    delimiter=",",
    fmt="%s",
    header="equipo,pais,ganados,empatados,perdidos,goles_favor,goles_contra,puntos,diferencia_goles",
    comments="",
    encoding="utf-8"
)

print("Archivo tabla_posiciones.csv creado con éxito.")


plt.figure(figsize=(12, 6))
barras = plt.bar(equipos_ord, puntos_ord, color="#1f77b4", edgecolor="black")

plt.title("Puntos obtenidos por cada equipo en la Champions League", fontsize=14, fontweight="bold")
plt.xlabel("Equipos", fontsize=12)
plt.ylabel("Puntos", fontsize=12)
plt.xticks(rotation=45, ha="right")
plt.ylim(0, max(puntos_ord) + 3)
plt.grid(axis="y", linestyle="--", alpha=0.6)


for barra in barras:
    altura = barra.get_height()
    plt.text(
        barra.get_x() + barra.get_width() / 2,
        altura + 0.3,
        f"{int(altura)}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("grafica_puntos.png", dpi=300)
print("Imagen grafica_puntos.png creada con éxito.")
plt.show()
