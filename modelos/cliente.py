class Cliente:

    def __init__(self, nombre: str, telefono: str, correo: str):
        self.nombre: str = nombre
        self.telefono: str = telefono
        self.correo: str = correo
        self.visitas: int = 0  

    def registrar_visita(self) -> None:
        self.visitas += 1

    def __str__(self) -> str:
        return f"{self.nombre} | Teléfono: {self.telefono} | Correo: {self.correo} | Visitas: {self.visitas}"