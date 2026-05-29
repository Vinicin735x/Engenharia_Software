from estrategia_frete import EstrategiaFrete

"""
Contexto do Padrão Strategy. O Pedido delega o cálculo de frete
para a estratégia configurada, sem conhecer seus detalhes internos.
"""

class Pedido:
    """
    Representa um pedido. Não calcula frete — delega para a estratégia.
    """

    def __init__(self, peso_kg: float):
        self._peso_kg = peso_kg
        self._estrategia: EstrategiaFrete = None

    def set_estrategia(self, estrategia: EstrategiaFrete):
        """
        Define ou troca a estratégia em tempo de execução.
        """

        self._estrategia = estrategia

    def calcular_frete(self) -> float:
        """
        Delega o cálculo para a estratégia ativa.
        """
        if self._estrategia is None:
            raise ValueError("Nenhuma estratégia de frete definida.")
        return self._estrategia.calcular(self)

    @property
    def peso_kg(self) -> float:
        """
        Peso do pedido em kg — acessado pelas estratégias no cálculo.
        """
        return self._peso_kg