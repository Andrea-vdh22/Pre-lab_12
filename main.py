from tipos_curso import CursoGrabado, CursoEnVivo


def main():
    # 1. Creación de objetos
    curso_python = CursoGrabado("Fundamentos de Python", "principiante")
    curso_calculo = CursoEnVivo(
        titulo="Cálculo Diferencial",
        nivel="intermedio",
        horario="Martes y Jueves 2:00 PM",
        plataforma="Zoom",
        cupo_max=2
    )
    curso_git = CursoGrabado("Git y GitHub Básico", "Principiante")

    print("--- PRUEBAS DE INSCRIPCIÓN ---")
    # Inscripciones válidas
    curso_python.inscribir("Andrea Díaz")
    curso_python.inscribir("Angelina")

    # Intento de inscripción duplicada y nombre vacío
    curso_python.inscribir("Andrea Díaz")
    curso_python.inscribir(" ")

    print()
    # Inscripciones en curso en vivo hasta llenar y exceder el cupo
    curso_calculo.inscribir("Andrea Díaz")
    curso_calculo.inscribir("Martino")
    curso_calculo.inscribir("Cristina") # Excede cupo_max = 2

    # Verificación de copia encapsulada
    lista_externa = curso_python.obtener_inscritos()
    lista_externa.append("Intruso")
    print(f"\nInscritos reales en Python (protegidos): {curso_python.obtener_inscritos()}")

    # 2. Polimorfismo: recorrer lista sin comprobar tipos
    catalogo = [curso_python, curso_calculo, curso_git]
    print("\n--- CATÁLOGO DE CURSOS (POLIMORFISMO) ---")
    for curso in catalogo:
        print(curso.resumen())

    # 3. Filtrado por nivel "principiante"
    cursos_principiante = [c for c in catalogo if c.nivel == "principiante"]
    print(f"\n--- FILTRADO POR NIVEL PRINCIPIANTE ---")
    print(f"Total encontrados: {len(cursos_principiante)}")
    for c in cursos_principiante:
        print(f"- {c.titulo}")


if __name__ == "__main__":
    main()
