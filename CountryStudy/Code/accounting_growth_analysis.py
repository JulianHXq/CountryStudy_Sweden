
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

# load excel file
df = pd.read_excel(
   r"C:\Users\User\Desktop\MacroAvnz_LP\CountryStudy\Data\PennWorldTable_data.xlsx",
   sheet_name="Sheet2",
)
# mantener solo columnas donde identifier == "labsh"
df = df.loc[:,df.iloc[1] == "csh_i"]
years = list(range(1947, 2024))
df.index = years

df.columns = df.iloc[0]
df = df.drop(index=[1947,1948,1949])  # eliminar filas de identificadores y años anteriores a 1950
df.head()
df.index = df.index.astype(int) 
df = df.astype(float)

# Definicion de bloques de paises
nordic = ["Denmark", "Finland", "Norway", "Iceland"]
df["Nordics"] = df[nordic].mean(axis=1)
europe = ["Spain", "France", "Italy", "United Kingdom"]
df["Europe"] = df[europe].mean(axis=1)

#Drop de países no seleccionados
countries_to_drop = [col for col in df.columns if col not in selected_countries + ["Nordics", "Europe","Sweden", "United States", "Germany"]]
df = df.drop(columns=countries_to_drop)

# cambio logarítmico
df_log = df.rolling(window=20).mean().dropna() #np.log(df).diff().dropna()

countries = df_log.columns
n = len(countries)

# definir número de columnas
ncols = 2
nrows = math.ceil(n / ncols)

fig, axes = plt.subplots(nrows, ncols, figsize=(12, 3*nrows), sharex=True)

# convertir axes a array plano
axes = axes.flatten()

for i, country in enumerate(countries):
    
    axes[i].plot(df_log.index, df_log[country],
                 color='#0B3D91',
                 linewidth=1.5)
    
    axes[i].set_title(country)
    axes[i].set_ylabel("Δ ln(K)")
    
    axes[i].grid(False)
    axes[i].spines['top'].set_visible(False)
    axes[i].spines['right'].set_visible(False)

# eliminar subplots vacíos si hay número impar
for j in range(i+1, len(axes)):
    fig.delaxes(axes[j])

# xlabel solo abajo
for ax in axes[-ncols:]:
    ax.set_xlabel("Año")

plt.suptitle("Cambio logarítmico del capital real per cápita (media móvil 5 años)",
             fontsize=14, y=0.98)

plt.xlim(1955, 2022)

plt.tight_layout()

plt.savefig("C:/Users/User/Desktop/MacroAvnz_LP/CountryStudy/Outcomes/capital_log_multiplot.png",
            dpi=300, bbox_inches="tight")

plt.show()
#--------------------------------------------------------------------------------
# load excel file
df = pd.read_excel(
   r"C:\Users\User\Desktop\MacroAvnz_LP\CountryStudy\Data\PennWorldTable_data.xlsx",
   sheet_name="Sheet2",
)
# mantener solo columnas donde identifier == "labsh"
df = df.loc[:,df.iloc[1] == "rgdpna"]
years = list(range(1947, 2024))
df.index = years

df.columns = df.iloc[0]
df = df.drop(index=[1947,1948,1949])  # eliminar filas de identificadores y años anteriores a 1950
df.head()
df.index = df.index.astype(int)
df = df.astype(float)

# Definicion de bloques de paises
nordic = ["Denmark", "Finland", "Norway", "Iceland"]
df["Nordics"] = df[nordic].mean(axis=1)
europe = ["Spain", "France", "Italy", "United Kingdom"]
df["Europe"] = df[europe].mean(axis=1)

#Drop de países no seleccionados
countries_to_drop = [col for col in df.columns if col not in selected_countries + ["Nordics", "Europe","Sweden", "United States", "Germany"]]
df = df.drop(columns=countries_to_drop)

# Smooth con media móvil 5 años
df_smooth = df.rolling(window=5).mean().dropna()

df_norm = df_smooth / df_smooth.iloc[0] * 100
df_norm.head()

plt.figure(figsize=(10,6))
for country in df_norm.columns:
    plt.plot(df_norm.index, df_norm[country], label=country)
plt.title("PIB real per cápita en economías nórdicas y desarrolladas (1955 - 2022) (suavizado con media móvil 5 años)")
plt.xlabel("Año")
plt.ylabel("Índice (1950 = 100)")
plt.xlim(1954, 2022)
plt.legend()
plt.grid(False)
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.savefig("C:/Users/User/Desktop/MacroAvnz_LP/CountryStudy/Outcomes/pib_nordicos.png", dpi=300,bbox_inches= "tight")  
plt.show()

#--------------------------------------------------------------------------------
#Graficar el pib de suecia
df_sweden = df['Sweden']/1000
# media móvil a 10 años
trend_10y = df_sweden.rolling(window=10).mean()
plt.figure(figsize=(10,6))
# serie original
plt.plot(df_sweden.index, df_sweden,
         label='Suecia (PIB real per cápita)',
         linewidth=1.5)
# tendencia punteada, delgada y azul oscura
plt.plot(trend_10y.index, trend_10y,
         label='Tendencia de crecimiento a 10 años',
         linestyle=':',
         linewidth=1,
         color='darkblue')
plt.title("PIB real per cápita de Suecia (1950 – 2022)")
plt.xlabel("Año")
plt.ylabel("Miles de dólares internacionales")
plt.xlim(1950, 2022)
plt.legend()
plt.grid(False)
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.savefig("C:/Users/User/Desktop/MacroAvnz_LP/CountryStudy/Outcomes/pib_suecia.png",
            dpi=300, bbox_inches="tight")
plt.show()
#-------------------------------------------------------------------------------
#Analisis consolidado descomponiendo por  participacion laboral en el GDP
# load excel file
df_2 = pd.read_excel(
   r"C:\Users\User\Desktop\MacroAvnz_LP\CountryStudy\Data\PennWorldTable_data.xlsx",
   sheet_name="Sheet2",
)

# eliminar segunda fila
df_2 = df_2.drop(index=2) 
df_2 = df_2.drop(index=3)
df_2.columns = df_2.iloc[0]
df_2 = df_2.drop(index=0)

# obtener la fila de identificadores (ahora es la fila 1 después de eliminar la anterior)
identifiers = df_2.iloc[0]

# mantener solo columnas donde identifier == "labsh"
df_2 = df_2.loc[:,df_2.iloc[0] == "labsh"]
years = list(range(1950, 2024))
df_2.index = years

df_2 = df_2.drop(index=[1950])
df_2.head()
df_2.index = df_2.index.astype(int)
df_2 = df_2.astype(float)

# Definicion de bloques de paises
nordic = ["Denmark", "Finland", "Norway", "Iceland"]
europe = ["Spain", "France", "Italy", "United Kingdom"]

selected_countries = ["Sweden", "United States", "Germany"]

#Construccion del dataframe para graficar
df_plot = pd.DataFrame(index=df_2.index)

# países individuales
for c in selected_countries:
    df_plot[c] = df_2[c]

# promedios
df_plot["Nordic avg"] = df_2[nordic].mean(axis=1)
df_plot["Europe avg"] = df_2[europe].mean(axis=1)


# =========================
# Graficar
# =========================

plt.figure(figsize=(10,6))

for country in df_plot.columns:
    
    # media móvil 5 años
    ma_5 = df_plot[country].rolling(window=5).mean()
    
    avg = ma_5.mean()
    
    plt.plot(
        df_plot.index,
        ma_5,
        label=f"{country} (MA5 prom={avg:.3f})"
    )

plt.title("Participación de la remuneración laboral en el PIB (Media móvil 5 años)")
plt.xlabel("Año")
plt.ylabel("Labour share (labsh)")
plt.legend()
plt.grid(True)

plt.savefig(
    "C:/Users/User/Desktop/MacroAvnz_LP/CountryStudy/Outcomes/labsh_groups.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

df_2 = pd.read_excel(
   r"C:\Users\User\Desktop\MacroAvnz_LP\CountryStudy\Data\PennWorldTable_data.xlsx",
   sheet_name="Sheet2",
)

# eliminar segunda fila
df_2 = df_2.drop(index=2) 
df_2.columns = df_2.iloc[0]
#df_2 = df_2.drop(index=0)

years = list(range(1948, 2024))
df_2.index = years

df_2.head()

df_2.columns = pd.MultiIndex.from_arrays(df_2.iloc[:2].values)
df_2 = df_2.iloc[2:]
df_2.index = df_2.index.astype(int)

df_2 = df_2.astype(float)
df_2.columns.names = ["country", "variable"]

# Definicion de bloques de paises
nordic = ["Denmark", "Finland", "Norway", "Iceland"]
europe = ["Spain", "France", "Italy", "United Kingdom"]

selected_countries = ["Sweden", "United States", "Germany"]

def weighted_group(df, countries):

    pop = df[countries].xs("pop", level="variable", axis=1)

    weights = pop.div(pop.sum(axis=1), axis=0)

    result = {}

    for var in ["rgdpna", "rnna", "hc", "csh_i"]:

        data = df[countries].xs(var, level="variable", axis=1)

        result[var] = (data * weights).sum(axis=1)

    result["pop"] = pop.sum(axis=1)

    return pd.DataFrame(result)

nordic_df = weighted_group(df_2, nordic)
europe_df = weighted_group(df_2, europe)

sweden_df = df_2["Sweden"]
germany_df = df_2["Germany"]
us_df = df_2["United States"]

#Función de contabilida del crecimiento

def growth_accounting(df, start=1950, end=2024):

    # alpha promedio usando capital share (csh_i)
    period = (df.index >= start) & (df.index <= end)
    alpha = df.loc[period, "csh_i"].mean()

    # logs
    Y = np.log(df["rgdpna"])
    K = np.log(df["rnna"])
    L = np.log(df["pop"])
    H = np.log(df["hc"])

    # growth rates
    gY = Y.diff()
    gK = K.diff()
    gL = L.diff()
    gH = H.diff()

    # contribuciones
    investment = alpha * gK

    # 👇 LABOR TOTAL (population + human capital juntos)
    labor = (1 - alpha) * (gL + gH)

    # residual = productividad
    productivity = gY - investment - labor

    result = pd.DataFrame({
        "GDP": gY * 100,
        "Investment": investment * 100,
        "Labor": labor * 100,
        "Productivity": productivity * 100,
    })

    result["alpha_used"] = alpha

    return result

results = {
    "Nordic": growth_accounting(nordic_df),
    "Europe": growth_accounting(europe_df),
    "Sweden": growth_accounting(sweden_df),
    "Germany": growth_accounting(germany_df),
    "United States": growth_accounting(us_df)
}

# 🔎 Verificación que suma correctamente
test = results["Sweden"]

test["check"] = (
    test["Investment"]
    + test["Labor"]
    + test["Productivity"]
)

print((test["GDP"] - test["check"]).mean())


# Tabla final promedio 1950–1985
final_table = pd.DataFrame()

for name, df in results.items():

    period = (df.index >= 1950) & (df.index <= 2024)

    avg = df.loc[period, [
        "GDP",
        "Investment",
        "Labor",
        "Productivity"
    ]].mean()

    avg["Productivity share"] = avg["Productivity"] / avg["GDP"] * 100

    final_table[name] = avg

final_table = final_table.T

print(final_table.round(2))

#------------------------------------------------------------------------

# =========================
# 1. CONTRIBUCIONES (% del PIB)
# =========================

sweden = results["Sweden"].copy()
sweden = sweden.dropna()

sweden["decade"] = (sweden.index // 10) * 10

decade_avg = sweden.groupby("decade")[["GDP", "Investment", "Labor"]].mean()

decade_pct_gdp = pd.DataFrame({
    "Contribución del Capital": decade_avg["Investment"] / decade_avg["GDP"] * 100,
    "Contribución del Trabajo": decade_avg["Labor"] / decade_avg["GDP"] * 100
})


# =========================
# 2. PARTICIPACIONES (α)
# =========================

alpha_df = sweden_df.loc[1950:2023].copy()

alpha_df["decade"] = (alpha_df.index // 10) * 10

alpha_decade = alpha_df.groupby("decade")["csh_i"].mean()

alpha_pct = alpha_decade * 100
labor_pct = (1 - alpha_decade) * 100


# =========================
# 3. GRAFICA
# =========================
dark_blue = "#0B3D91"
light_blue = "#5DADE2"

fig, ax1 = plt.subplots()


# BARRAS
decade_pct_gdp.plot(
    kind="bar",
    ax=ax1,
    width=0.7,
    color=[dark_blue, light_blue]
)

ax1.set_ylabel("Contribución al crecimiento (% del PIB)")
ax1.set_xlabel("Década")


# SEGUNDO EJE
ax2 = ax1.twinx()

ax2.plot(
    range(len(alpha_pct)),
    alpha_pct,
    marker="o",
    linewidth=2,
    color=dark_blue,
    label="Compensación al capital (α)"
)

ax2.plot(
    range(len(labor_pct)),
    labor_pct,
    marker="o",
    linewidth=2,
    linestyle="--",
    color=light_blue,
    label="Compensación al trabajo (1 − α)"
)

ax2.set_ylabel("Participación estructural (%)")


# LEYENDA
handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()

ax2.legend(handles1 + handles2, labels1 + labels2, loc="upper left")


plt.title("Suecia: contribución al crecimiento y participación estructural")
plt.savefig("C:/Users/User/Desktop/MacroAvnz_LP/CountryStudy/Outcomes/growth_accounting_suecia.png", dpi=300, bbox_inches="tight")
plt.show()