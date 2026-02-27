#Conversor Simple de unidades fisicas
import os # = Sistema operativo

def clear():
    os.system('cls')

clear()


def convertir(cantidad: float, u_inicial: str, u_final: str) -> float:
    try:
        factor_conversion = equival[u_inicial + "_" + u_final]
    except KeyError:
        return f"No tengo registrada ninguna relacion entre {u_inicial} y {u_final}. Intenta otra cosa"
    valor_final = float(cantidad * factor_conversion)
    return f"Tus {cantidad} {u_inicial} serian {valor_final} {u_final}!"

#declaramos variable
cantidad = 10.0

#Diccionario
equival = {

# =========================
# longitud
# =========================
"mm_m": 1e-3,
"cm_m": 1e-2,
"km_m": 1e3,
"m_mm": 1e3,
"m_cm": 1e2,
"m_km": 1e-3,

"in_m": 0.0254,
"ft_m": 0.3048,
"yd_m": 0.9144,
"mi_m": 1609.344,

"m_in": 39.37007874,
"m_ft": 3.280839895,
"m_yd": 1.093613298,
"m_mi": 1/1609.344,

"in_cm": 2.54,
"cm_in": 1/2.54,

"ft_cm": 30.48,
"cm_ft": 1/30.48,

"ft_in": 12,
"in_ft": 1/12,

# =========================
# area
# =========================
"cm2_m2": 1e-4,
"mm2_m2": 1e-6,
"m2_cm2": 1e4,
"m2_mm2": 1e6,

"in2_m2": 0.00064516,
"m2_in2": 1/0.00064516,

# =========================
# volumen
# =========================
"ml_l": 1e-3,
"l_ml": 1e3,

"cm3_m3": 1e-6,
"m3_cm3": 1e6,

"l_m3": 1e-3,
"m3_l": 1e3,

"in3_m3": 1.6387064e-5,
"m3_in3": 1/1.6387064e-5,

"ft3_m3": 0.0283168,
"m3_ft3": 1/0.0283168,

"gal_l": 3.78541,
"l_gal": 1/3.78541,

# =========================
# masa
# =========================
"mg_g": 1e-3,
"g_kg": 1e-3,
"kg_g": 1e3,
"g_mg": 1e3,

"lb_kg": 0.45359237,
"kg_lb": 1/0.45359237,

"oz_kg": 0.0283495,
"kg_oz": 1/0.0283495,

# =========================
# tiempo
# =========================
"s_min": 1/60,
"min_s": 60,
"min_h": 1/60,
"h_min": 60,
"h_s": 3600,
"s_h": 1/3600,

"day_h": 24,
"h_day": 1/24,

# =========================
# velocidad
# =========================
"kmh_ms": 1/3.6,
"ms_kmh": 3.6,

"mph_ms": 0.44704,
"ms_mph": 1/0.44704,

# =========================
# fuerza
# =========================
"kgf_n": 9.80665,
"n_kgf": 1/9.80665,

"lbf_n": 4.44822,
"n_lbf": 1/4.44822,

# =========================
# presion
# =========================
"atm_pa": 101325,
"pa_atm": 1/101325,

"bar_pa": 1e5,
"pa_bar": 1e-5,

"mmhg_pa": 133.322,
"pa_mmhg": 1/133.322,

"psi_pa": 6894.76,
"pa_psi": 1/6894.76,

"atm_bar": 1.01325,
"bar_atm": 1/1.01325,

# =========================
# energia
# =========================
"cal_j": 4.184,
"j_cal": 1/4.184,

"kcal_j": 4184,
"j_kcal": 1/4184,

"kwh_j": 3.6e6,
"j_kwh": 1/3.6e6,

"ev_j": 1.602176634e-19,
"j_ev": 1/1.602176634e-19,

# =========================
# potencia
# =========================
"hp_w": 745.7,
"w_hp": 1/745.7,

# =========================
# densidad
# =========================
"gcm3_kgm3": 1000,
"kgm3_gcm3": 1/1000,

# =========================
# flujo volumetrico
# =========================
"m3s_ls": 1000,
"ls_m3s": 1/1000,

"m3h_m3s": 1/3600,
"m3s_m3h": 3600,

# =========================
# cantidad de sustancia
# =========================
"mol_kmol": 1e-3,
"kmol_mol": 1e3,

# =========================
# concentracion
# =========================
"moll_molm3": 1000,
"molm3_moll": 1/1000,
}

listo = False

while listo == False:
    print("Convertor de unidades")
    print("¿De qué unidad partes?")
    unit1 = input()
    unit1normal = unit1.strip().lower()

    print("¿Qué cantidad?")
    cantidad = input()
    try:
        cantidad = float(cantidad)  # intenta convertir a float
    except ValueError:
        print("Error: Debes poner un número.")
        input()
        clear()
        continue


    print("¿A qué unidad vas?")
    unit2 = input("")
    unit2normal = unit2.strip().lower()

    #Output
    print(convertir(cantidad, unit1normal, unit2normal))

    #Reiniciamos el loop si no encontro unidad
    print("¿Satisfecho? si/no")
    desicion = input()
    desicion = desicion.strip().lower()
    if desicion == "si":
        print("")
        print("Bye bye")
        break
    else:
        clear()
        print("Vamos de vuelta")
        continue

    