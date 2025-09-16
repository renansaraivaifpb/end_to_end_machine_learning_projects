from abc import ABC, abstractmethod

# 1. Interface do Produto (A ideia geral de um "café")
class Cafe(ABC):
    """
    A Interface do Produto declara as operações que todos os produtos concretos
    devem implementar.
    """
    @abstractmethod
    def preparar(self) -> str:
        pass

# 2. Produtos Concretos (Os tipos específicos de café)
class Espresso(Cafe):
    """
    Produto Concreto: Espresso
    """
    def preparar(self) -> str:
        return "Preparando um Espresso forte e encorpado."

class Latte(Cafe):
    """
    Produto Concreto: Latte
    """
    def preparar(self) -> str:
        return "Preparando um Latte cremoso com leite vaporizado."

class Cappuccino(Cafe):
    """
    Produto Concreto: Cappuccino
    """
    def preparar(self) -> str:
        return "Preparando um Cappuccino com espuma de leite e um toque de chocolate."

# 3. A Fábrica (A máquina de café)
class MaquinaDeCafe:
    """
    A Factory que cria o tipo de café solicitado.
    """
    def fazer_cafe(self, tipo: str) -> Cafe:
        """
        O método fábrica. Ele cria e retorna um objeto de café com base no tipo.
        """
        if tipo.lower() == 'espresso':
            return Espresso()
        elif tipo.lower() == 'latte':
            return Latte()
        elif tipo.lower() == 'cappuccino':
            return Cappuccino()
        else:
            raise ValueError(f"Desculpe, não sabemos fazer '{tipo}'.")

# --- Código Cliente ---
# O cliente usa a fábrica para obter o café que deseja, sem saber os detalhes
# de como cada um é criado.

if __name__ == "__main__":
    maquina = MaquinaDeCafe()

    # Pedindo um Espresso
    cafe1 = maquina.fazer_cafe("espresso")
    print(cafe1.preparar())
    # Saída: Preparando um Espresso forte e encorpado.

    # Pedindo um Latte
    cafe2 = maquina.fazer_cafe("latte")
    print(cafe2.preparar())
    # Saída: Preparando um Latte cremoso com leite vaporizado.
    
    # Pedindo um Cappuccino
    cafe3 = maquina.fazer_cafe("cappuccino")
    print(cafe3.preparar())
    # Saída: Preparando um Cappuccino com espuma de leite e um toque de chocolate.

    # Tentando pedir um café que não existe
    try:
        cafe_desconhecido = maquina.fazer_cafe("Mocha")
        print(cafe_desconhecido.preparar())
    except ValueError as e:
        print(e)
        # Saída: Desculpe, não sabemos fazer 'Mocha'.
