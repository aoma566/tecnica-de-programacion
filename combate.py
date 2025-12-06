# Ejemplo de Técnicas de Programación en Python:
# Abstracción, Encapsulación, Herencia y Polimorfismo

# --------------------------
# Clase base: Personaje
# --------------------------
# Aplica la ABSTRACCIÓN → representa un personaje genérico
# Aplica la ENCAPSULACIÓN → atributos y métodos dentro de la clase
class Personaje:

    def __init__(self, nombre, ataque, magia, defensa, vida):
        # Atributos comunes para todos los personajes
        self.nombre = nombre
        self.ataque = ataque
        self.magia = magia
        self.defensa = defensa
        self.vida = vida

    # Muestra los atributos del personaje
    def atributos(self):
        print(f"\n{self.nombre}:")
        print("• Ataque:", self.ataque)
        print("• Magia:", self.magia)
        print("• Defensa:", self.defensa)
        print("• Vida:", self.vida)

    # Verifica si el personaje sigue vivo
    def esta_vivo(self):
        return self.vida > 0

    # Permite restar vida al personaje
    def recibir_daño(self, cantidad):
        self.vida -= cantidad
        if self.vida < 0:
            self.vida = 0

    # Método genérico de ataque (será sobrescrito en clases hijas)
    def atacar(self, enemigo):
        daño = max(0, self.ataque - enemigo.defensa)
        enemigo.recibir_daño(daño)
        print(f"{self.nombre} causa {daño} de daño a {enemigo.nombre}")


# -----------------------------------
# Clase hija: Arquero
# HERENCIA desde Personaje
# Aplica POLIMORFISMO al redefinir atacar()
# -----------------------------------
class Arquero(Personaje):

    def __init__(self, nombre, ataque, magia, defensa, vida, precision):
        super().__init__(nombre, ataque, magia, defensa, vida)
        self.precision = precision  # valor que aumenta el daño

    # Sobreescritura del método atacar → POLIMORFISMO
    def atacar(self, enemigo):
        daño = max(0, (self.ataque + self.precision) - enemigo.defensa)
        enemigo.recibir_daño(daño)
        print(f"{self.nombre} dispara una flecha e inflige {daño} de daño a {enemigo.nombre}")

    # Método extendido con atributos propios
    def atributos(self):
        super().atributos()
        print("• Precisión:", self.precision)


# -----------------------------------
# Clase hija: Hechicero
# HERENCIA desde Personaje
# POLIMORFISMO en atacar()
# -----------------------------------
class Hechicero(Personaje):

    def __init__(self, nombre, ataque, magia, defensa, vida, poder_mistico):
        super().__init__(nombre, ataque, magia, defensa, vida)
        self.poder_mistico = poder_mistico

    # POLIMORFISMO → cambia la forma de calcular el daño
    def atacar(self, enemigo):
        daño = max(0, (self.magia * self.poder_mistico) - enemigo.defensa)
        enemigo.recibir_daño(daño)
        print(f"{self.nombre} lanza un hechizo e inflige {daño} de daño a {enemigo.nombre}")

    def atributos(self):
        super().atributos()
        print("• Poder Místico:", self.poder_mistico)


# -----------------------------------
# Función de combate entre dos personajes
# -----------------------------------
def combate(j1, j2):
    turno = 1

    # El combate continúa mientras ambos estén vivos
    while j1.esta_vivo() and j2.esta_vivo():
        print(f"\n======= Turno {turno} =======")

        # Turno del primer jugador
        j1.atacar(j2)

        # Si el segundo sigue vivo, contraataca
        if j2.esta_vivo():
            j2.atacar(j1)

        turno += 1

    # Resultado final del combate
    print("\n===== FIN DEL COMBATE =====")
    if j1.esta_vivo():
        print("Ganador:", j1.nombre)
    else:
        print("Ganador:", j2.nombre)


# -------------------------
# Creación de objetos
# -------------------------
arquero = Arquero("Legolas", 18, 5, 4, 120, precision=6)
hechicero = Hechicero("Merlin", 8, 20, 3, 100, poder_mistico=2)

# Mostrar atributos iniciales
arquero.atributos()
hechicero.atributos()

# Iniciar combate
combate(arquero, hechicero)
