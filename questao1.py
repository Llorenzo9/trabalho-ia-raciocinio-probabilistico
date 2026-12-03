
# Trabalho de Inteligência Artificial
# Raciocínio Probabilístico - Rede Bayesiana

# Probabilidade do volante estar desgastado
P_Flw = {
    True: 0.20,
    False: 0.80
}

# Probabilidade do dínamo deslizar
P_R = {
    True: 0.90,   # Flw = True
    False: 0.60   # Flw = False
}

# Probabilidade de mostrar tensão
P_V = {
    True: 0.10,   # R = True
    False: 0.95   # R = False
}

# Cálculo de P(R=True | Str=snow_covered)
P_R_snow = (
    P_R[True] * P_Flw[True]
    + P_R[False] * P_Flw[False]
)

# Probabilidade complementar
P_not_R_snow = 1 - P_R_snow

# Regra da probabilidade total
P_V_snow = (
    P_V[True] * P_R_snow
    + P_V[False] * P_not_R_snow
)

print("Rede Bayesiana - Diagnóstico do Farol")
print("------------------------------------")
print(f"P(R=True | snow) = {P_R_snow:.3f}")
print(f"P(R=False | snow) = {P_not_R_snow:.3f}")
print(f"P(V=True | snow) = {P_V_snow:.3f}")
print(f"Resultado percentual = {P_V_snow * 100:.1f}%")
