from curso import Curso


class CursoGrabado(Curso):
    def resumen(self) -> str:
        base = super().resumen()
        return f"{base} | Modalidad: Grabado (avanzas a tu propio ritmo, sin horario fijo)."


class CursoEnVivo(Curso):
    def __init__(self, titulo: str, nivel: str, horario: str, plataforma: str, cupo_max: int):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante: str) -> bool:
        if len(self._inscritos) >= self.cupo_max:
            print(f"[Cupo lleno] No hay vacantes para '{nombre_estudiante.strip()}' en '{self.titulo}' (Máx: {self.cupo_max}).")
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self) -> str:
        base = super().resumen()
        return (
            f"{base}/{self.cupo_max} | Modalidad: En Vivo | "
            f"Plataforma: {self.plataforma} | Horario: {self.horario}"
        )