import diario_corrida

print(diario_corrida.calcular_resumo([]))

corridas_teste = [
    {
        "distancia_km": 5.0,
        "tempo_min": 30.0,
        "pace": 6.0
    },
    {
        "distancia_km": 3.0,
        "tempo_min": 24.0,
        "pace": 8.0
    }
]

print(diario_corrida.calcular_resumo(corridas_teste))