"""
Clases para sistemas auxiliares: Partículas, Combos, Logros y Textos Flotantes
"""
import pygame
import time
import random
import math

# Definiciones de colores (Asegúrate de que existan en config.py)
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS = (100, 100, 100)
ROJO = (255, 50, 50)
AZUL = (50, 150, 255)
VERDE_JUEGO = (76, 175, 80)
AMARILLO = (255, 215, 0)
PURPURA = (180, 70, 200)

# CLASE PARTÍCULA
class Particula:
    # ... (El resto de la clase Particula no cambia)
    def __init__(self, x, y, color, tipo, intensidad=1.0):
        self.x = x
        self.y = y
        self.color = color
        self.vida = random.randint(30, 60)
        self.tipo = tipo
        
        if tipo == "magia":
            self.velocidad_x = random.uniform(-2, 2) * intensidad
            self.velocidad_y = random.uniform(-2, 2) * intensidad
            self.radio = random.randint(2, 5)
        elif tipo == "fuego":
            self.velocidad_x = random.uniform(-1, 1) * intensidad
            self.velocidad_y = random.uniform(-3, -1) * intensidad
            self.radio = random.randint(3, 6)
        elif tipo == "hielo":
            self.velocidad_x = random.uniform(-1, 1) * intensidad
            self.velocidad_y = random.uniform(-1, 1) * intensidad
            self.radio = random.randint(2, 4)
        
    def actualizar(self):
        self.x += self.velocidad_x
        self.y += self.velocidad_y
        self.vida -= 1
        return self.vida > 0

    def dibujar(self, superficie):
        if self.vida > 0:
            alpha = max(0, int(255 * (self.vida / 60)))
            color_con_alpha = self.color + (alpha,)
            
            # Crear una superficie para dibujar la partícula con transparencia
            s = pygame.Surface((self.radio * 2, self.radio * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, color_con_alpha, (self.radio, self.radio), self.radio)
            superficie.blit(s, (self.x - self.radio, self.y - self.radio))

# CLASE SISTEMA DE PARTÍCULAS AVANZADO
class SistemaParticulasAvanzado:
    # ... (El resto de la clase SistemaParticulasAvanzado no cambia)
    def __init__(self):
        self.particulas = []

    def crear_efecto_explosion(self, x, y, color, tipo, intensidad):
        for _ in range(int(30 * intensidad)):
            self.particulas.append(Particula(x, y, color, tipo, intensidad))
    
    def crear_efecto_aura(self, x, y, radio, color, num_particulas):
        for _ in range(num_particulas):
            angulo = random.uniform(0, 2 * 3.14159)
            distancia = random.uniform(0, radio)
            px = x + distancia * math.cos(angulo)
            py = y + distancia * math.sin(angulo)
            self.particulas.append(Particula(px, py, color, "magia", 0.5))

    def crear_efecto_remolino(self, x, y, radio, color, num_particulas):
        for i in range(num_particulas):
            angulo = (i / num_particulas) * 2 * 3.14159
            px = x + radio * math.cos(angulo)
            py = y + radio * math.sin(angulo)
            p = Particula(px, py, color, "magia", 0.1)
            p.velocidad_x += -math.sin(angulo) * 1.5
            p.velocidad_y += math.cos(angulo) * 1.5
            self.particulas.append(p)

    def actualizar(self):
        self.particulas = [p for p in self.particulas if p.actualizar()]

    def dibujar(self, superficie):
        for p in self.particulas:
            p.dibujar(superficie)
            
# CLASE SISTEMA COMBOS
class SistemaCombos:
    # ... (El resto de la clase SistemaCombos no cambia)
    def __init__(self):
        self.combo_actual = 0
        self.tiempo_ultimo_acierto = 0
        self.ventana_combo = 2.0  # segundos
        self.multiplicador_base = 1.0
        self.max_combo = 0
    
    def registrar_acierto(self, tiempo_actual):
        if tiempo_actual - self.tiempo_ultimo_acierto <= self.ventana_combo:
            self.combo_actual += 1
        else:
            self.combo_actual = 1  # Nuevo combo
            
        self.multiplicador_combo = self.multiplicador_base + (self.combo_actual // 5 * 0.5)
        self.tiempo_ultimo_acierto = tiempo_actual
        self.max_combo = max(self.max_combo, self.combo_actual)
        return self.combo_actual
        
    def reiniciar_combo(self):
        self.combo_actual = 0
        self.multiplicador_combo = self.multiplicador_base
        
    def tiempo_restante_combo(self, tiempo_actual):
        if self.combo_actual == 0:
            return 0
        return max(0, self.ventana_combo - (tiempo_actual - self.tiempo_ultimo_acierto))

# CLASE POWER UP
class PowerUp:
    # ... (El resto de la clase PowerUp no cambia)
    def __init__(self, tipo):
        self.tipo = tipo
        self.activo = False
        self.tiempo_activacion = 0
        self.duracion = 10 # segundos
        
        if tipo == "DOBLE_DANO":
            self.nombre = "Doble Daño"
            self.icono = "⚔️"
            self.color = ROJO
        elif tipo == "REGENERACION":
            self.nombre = "Regeneración"
            self.icono = "✨"
            self.color = VERDE_JUEGO
        elif tipo == "MANA_INFINITO":
            self.nombre = "Mana Infinito"
            self.icono = "💎"
            self.color = AZUL
        elif tipo == "CRITICO":
            self.nombre = "Crítico"
            self.icono = "⚡"
            self.color = AMARILLO

    def activar(self):
        self.activo = True
        self.tiempo_activacion = time.time()
        
    def actualizar(self):
        if self.activo and (time.time() - self.tiempo_activacion) >= self.duracion:
            self.activo = False
        return self.activo
    
    def tiempo_restante(self):
        if self.activo:
            return max(0, self.duracion - (time.time() - self.tiempo_activacion))
        return 0

# CLASE SISTEMA LOGROS
class SistemaLogros:
    # ... (El resto de la clase SistemaLogros no cambia)
    def __init__(self):
        self.logros = {
            "PRIMERA_VICTORIA": {"nombre": "Primer Enemigo", "desc": "Derrota a tu primer enemigo", "obtenido": False},
            "COMBO_5": {"nombre": "Racha de 5", "desc": "Consigue un combo de 5", "obtenido": False},
            "COMBO_10": {"nombre": "Maestro del Ritmo", "desc": "Consigue un combo de 10", "obtenido": False},
            "PUNTOS_1000": {"nombre": "Mil Puntos", "desc": "Alcanza 1000 puntos", "obtenido": False},
            "SUPER_EFECTIVO": {"nombre": "Elementalista", "desc": "Lanza un hechizo super efectivo", "obtenido": False},
            "NIVEL_5": {"nombre": "Aprendiz", "desc": "Alcanza el nivel 5", "obtenido": False},
            "NIVEL_10": {"nombre": "Mago", "desc": "Alcanza el nivel 10", "obtenido": False},
            "ENEMIGO_10": {"nombre": "Cazador", "desc": "Derrota 10 enemigos", "obtenido": False},
        }
        self.notificacion_activa = None
        self.tiempo_notificacion = 0
        
    def verificar_logro(self, clave):
        if not self.logros[clave]["obtenido"]:
            self.logros[clave]["obtenido"] = True
            self.notificacion_activa = self.logros[clave]
            self.tiempo_notificacion = time.time()
            
    def dibujar_notificacion(self, superficie):
        if self.notificacion_activa and (time.time() - self.tiempo_notificacion) < 3:
            # Reutiliza una de las fuentes si no tienes FONT_MEDIANA_JUEGO definida
            try:
                from config import FONT_MEDIANA_JUEGO, CYAN
            except ImportError:
                FONT_MEDIANA_JUEGO = pygame.font.Font(None, 30)
                CYAN = (91, 192, 222)
            
            ancho_not = 350
            alto_not = 70
            x = (superficie.get_width() - ancho_not) // 2
            y = 50
            
            pygame.draw.rect(superficie, NEGRO, (x, y, ancho_not, alto_not), border_radius=10)
            pygame.draw.rect(superficie, CYAN, (x, y, ancho_not, alto_not), 3, border_radius=10)
            
            texto_titulo = FONT_MEDIANA_JUEGO.render("¡LOGRO DESBLOQUEADO!", True, CYAN)
            superficie.blit(texto_titulo, (x + 10, y + 5))
            
            texto_nombre = FONT_MEDIANA_JUEGO.render(f"🏅 {self.notificacion_activa['nombre']}", True, BLANCO)
            superficie.blit(texto_nombre, (x + 10, y + 35))
            
            texto_desc = FONT_MEDIANA_JUEGO.render(self.notificacion_activa['desc'], True, GRIS)
            superficie.blit(texto_desc, (x + 10, y + 55))

# --- NUEVO SISTEMA (MODIFICADO DESDE EL ANTERIOR) ---
# CLASE TEXTO FLOTANTE (Para daño, puntos, etc.)
class TextoFlotante:
    def __init__(self, texto, color, x, y, size=30):
        self.texto = str(texto)
        self.color = color
        self.pos_x = x
        self.pos_y = y
        self.velocidad_y = -1  # Se mueve hacia arriba
        self.vida = 90         # Duración del texto (1.5 segundos a 60 FPS)
        self.font = pygame.font.Font(None, size)
    
    def actualizar(self):
        self.pos_y += self.velocidad_y
        self.vida -= 1
        return self.vida > 0
        
    def dibujar(self, superficie):
        # El texto se desvanece lentamente
        alpha = max(0, int(255 * (self.vida / 90)))
        render = self.font.render(self.texto, True, self.color)
        render.set_alpha(alpha)
        
        # Centrar el texto en la posición X
        superficie.blit(render, (self.pos_x - render.get_width() // 2, self.pos_y))
        
# CLASE SISTEMA DE TEXTOS FLOTANTES
class SistemaTextosFlotantes:
    def __init__(self):
        self.textos = []
        
    def agregar_texto(self, texto, color, x, y, size=30):
        self.textos.append(TextoFlotante(texto, color, x, y, size))
        
    def actualizar(self):
        # Mantener solo los textos que aún están vivos
        self.textos = [t for t in self.textos if t.actualizar()]
        
    def dibujar(self, superficie):
        for t in self.textos:
            t.dibujar(superficie)