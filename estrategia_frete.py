from abc import ABC, abstractmethod
"""
Padrão Strategy para cálculo de frete.
Para adicionar uma nova modalidade, basta criar uma subclasse de EstrategiaFrete
sem modificar nenhuma outra classe (Princípio Aberto/Fechado).
"""

class EstrategiaFrete(ABC):
    """Contrato que todas as modalidades de frete devem seguir."""
    @abstractmethod
    def calcular(self, pedido) -> float:
        """Retorna o valor do frete para o pedido recebido."""
        pass


class FreteSedex(EstrategiaFrete):
    def calcular(self, pedido) -> float:
        return 10.0 + (pedido.peso_kg * 1.5)

class FretePac(EstrategiaFrete):
    def calcular(self, pedido) -> float:
        return 5.0 + (pedido.peso_kg * 1.0)

class FreteTransportadora(EstrategiaFrete):
    def calcular(self, pedido) -> float:
        return 20.0 + (pedido.peso_kg * 3.0)

class FreteMotoboy(EstrategiaFrete):
    def calcular(self, pedido) -> float:
        return 15.0

class FreteDrone(EstrategiaFrete):
    def calcular(self, pedido) -> float:
        return 25.0