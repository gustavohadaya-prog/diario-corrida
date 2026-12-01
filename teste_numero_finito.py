import os
import diario_corrida

pasta = os.path.dirname(__file__)
caminho = os.path.join(pasta, "corridas_teste_numero_finito.json")

try:
    corridas = diario_corrida.carregar_corridas(
        caminho, permitir_ausente=False
    )
except ValueError as erro:
    if str(erro) != "distancia_km deve ser um número finito.":
        raise AssertionError("Rejeição por outro motivo")
    print(f"Arquivo rejeitado: {erro}")
else:
    raise AssertionError("Valor infinito foi aceito indevidamente.")

corrida_valida = {
    "distancia_km" : 5.0,
    "tempo_min" : 30.0,
    "pace" : 6.0,
    "data" : "2023-10-01",
}

diario_corrida.validar_corrida(corrida_valida)
print("Corrida válida foi aceita corretamente.")