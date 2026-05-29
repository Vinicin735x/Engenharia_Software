"""
Valida o Padrão Strategy trocando estratégias em tempo de execução.
Nenhuma lógica de frete existe aqui — apenas orquestração.
"""
from pedido import Pedido
from estrategia_frete import (
    FreteSedex, FretePac, FreteTransportadora, FreteMotoboy, FreteDrone
)


def main():
    print("*" * 30)
    print("Executando Versão Refatorada")
    print("*" * 30)

    pedido = Pedido(peso_kg=2.5)

    pedido.set_estrategia(FreteSedex())
    print(f"Frete SEDEX: R$ {pedido.calcular_frete():.2f}")

    pedido.set_estrategia(FretePac())
    print(f"Frete PAC: R$ {pedido.calcular_frete():.2f}")

    pedido.set_estrategia(FreteTransportadora())
    print(f"Frete TRANSPORTADORA: R$ {pedido.calcular_frete():.2f}")

    pedido.set_estrategia(FreteMotoboy())
    print(f"Frete MOTOBOY: R$ {pedido.calcular_frete():.2f}")

    pedido.set_estrategia(FreteDrone())
    print(f"Frete DRONE: R$ {pedido.calcular_frete():.2f}")

    print()
    print("--- Pedido diferente, mesma estratégia ---")
    pedido2 = Pedido(peso_kg=10.0)
    pedido2.set_estrategia(FretePac())
    print(f"Frete PAC (10kg): R$ {pedido2.calcular_frete():.2f}")

if __name__ == "__main__":
    main()