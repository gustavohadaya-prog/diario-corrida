import os
import diario_corrida


corridas_teste = [
    {
        "distancia_km": 5.0,
        "tempo_min": 30.0,
        "pace": 6.0,
        "data": "2026-12-01"
    }
]


endereco_arquivo = os.path.join(os.path.dirname(__file__), "corridas_teste_persistencia.json")

diario_corrida.salvar_corridas(corridas_teste, endereco_arquivo)
corridas_lidas = diario_corrida.carregar_corridas(endereco_arquivo, permitir_ausente=False)

print(corridas_teste == corridas_lidas)

