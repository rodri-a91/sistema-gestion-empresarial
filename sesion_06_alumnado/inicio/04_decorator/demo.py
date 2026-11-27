from abc import ABC, abstractmethod


class Emisor(ABC):
    @abstractmethod
    def emitir(self, numero: str) -> str: ...


class EmisorBasico(Emisor):
    def emitir(self, numero: str) -> str:
        if not numero.strip():
            raise ValueError("Número vacío")
        return f"Emitida {numero}"


class DecoradorBasico(Emisor):
    def __init__(self, interior: Emisor):
        self.interior = interior

    def emitir(self, numero: str) -> str:
        return self.interior.emitir(numero)


class ConRegistro(DecoradorBasico):
    def __init__(self, interior: Emisor, registros: list[str]):
        self.registros = registros

    def emitir(self, numero) -> str:
        self.registros.append(f"INICIO {numero}")
        resultado = super().emitir(numero)
        self.registros.append(f"FIN {numero}")
        return resultado


class ConContador(DecoradorBasico):
    def __init__(self, interior: Emisor):
        super().__init__(interior)
        self.exitos = 0

        def emitir(self, numero) -> str:
            try:
                resultados = super().emitir(numero)
                self.exitos += 1
                return resultados
            except ValueError:
                return "Fallo en la emisión"


def main() -> None:
    registros: list[str] = []
    emisor = ConRegistro(EmisorBasico(), registros)

    print(emisor.emitir("F-001"))
    print(registros)


if __name__ == "__main__":
    main()
