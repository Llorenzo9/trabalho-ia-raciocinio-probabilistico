# Trabalho de Inteligência Artificial
# Raciocínio Probabilístico - Rede Bayesiana

# Probabilidade do volante estar desgastado
P_Flw = {
    True: 0.20,
    False: 0.80
}

# Probabilidade de o dínamo deslizar
# considerando a rua coberta de neve
P_R_snow = {
    True: 0.80,   # Volante desgastado
    False: 0.55   # Volante não desgastado
}

# Probabilidade de apresentar tensão
P_V = {
    True: 0.10,   # Dínamo deslizando
    False: 0.95   # Dínamo não deslizando
}

# Cálculo da probabilidade de deslizamento na neve
P_R = (
    P_R_snow[True] * P_Flw[True]
    + P_R_snow[False] * P_Flw[False]
)

# Probabilidade complementar
P_not_R = 1 - P_R

# Regra da probabilidade total
P_V_snow = (
    P_V[True] * P_R
    + P_V[False] * P_not_R
)

print("Rede Bayesiana - Diagnóstico do Farol")
print("------------------------------------")
print(f"P(R=True | snow) = {P_R:.3f}")
print(f"P(R=False | snow) = {P_not_R:.3f}")
print(f"P(V=True | snow) = {P_V_snow:.3f}")
print(f"Resultado percentual = {P_V_snow * 100:.1f}%")
