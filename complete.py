# ============================================================
# config.py
"""
Configuración global del juego Maho no tsue: Minarai no boken
Contiene constantes, colores y configuración de fuentes
"""
import pygame

# Inicializar Pygame
pygame.init()

# Configuración de la pantalla
WIDTH, HEIGHT = 1000, 700

# Colores para menús
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS_CLARO = (240, 240, 240)
DORADO = (255, 215, 0)
ROJO_MENU = (220, 50, 50)
AZUL_CLARO = (100, 200, 255)
GRIS = (100, 100, 100)
VERDE = (76, 175, 80)
VERDE_OSCURO = (56, 142, 60)
CYAN = (91, 192, 222)

# Colores para el juego
ROJO = (255, 50, 50)
NARANJA = (255, 150, 50)
AZUL = (50, 150, 255)
CELESTE = (100, 200, 255)
VERDE_JUEGO = (50, 200, 100)
AMARILLO = (255, 255, 100)
PURPURA = (180, 70, 200)
VERDE_VIDA = (100, 255, 100)
AZUL_MANA = (100, 150, 255)
NARANJA_COMBO = (255, 200, 50)
ORO = (255, 215, 0)

# Configuración de fuentes para menús
try:
    FONT_TITULO_GRANDE = pygame.font.Font(None, 72)
    FONT_TITULO_MEDIANA = pygame.font.Font(None, 48)
    FONT_MEDIANA = pygame.font.Font(None, 36)
    FONT_PEQUENA = pygame.font.Font(None, 28)
    FONT_MUY_PEQUENA = pygame.font.Font(None, 20)
except:
    FONT_TITULO_GRANDE = pygame.font.SysFont('arial', 72)
    FONT_TITULO_MEDIANA = pygame.font.SysFont('arial', 48)
    FONT_MEDIANA = pygame.font.SysFont('arial', 36)
    FONT_PEQUENA = pygame.font.SysFont('arial', 28)
    FONT_MUY_PEQUENA = pygame.font.SysFont('arial', 20)

# Fuentes para el juego
FONT_GRANDE = pygame.font.Font(None, 48)
FONT_MEDIANA_JUEGO = pygame.font.Font(None, 36)
FONT_PEQUENA_JUEGO = pygame.font.Font(None, 28)
FONT_MINI = pygame.font.Font(None, 20)

# ============================================================
# estados.py
"""
Definición de estados del juego
"""

ESTADO_INICIO = "inicio"
ESTADO_MENU_PRINCIPAL = "menu_principal"
ESTADO_OPCIONES = "opciones"
ESTADO_AJUSTES = "ajustes"
ESTADO_INSTRUCCIONES = "instrucciones"
ESTADO_CREDITOS = "creditos"
ESTADO_SELECCION_DIFICULTAD = "seleccion_dificultad"
ESTADO_JUGANDO = "jugando"

# ============================================================
# juego/constantes_juego.py
"""
Constantes específicas del juego (hechizos, dificultades, etc.)
"""
from config import *

# Sistema de dificultades
DIFICULTADES = {
    "FACIL": {
        "hechizos": ["IGNIS", "GLACIUS", "VENTUS", "TERRA"],
        "multiplicador_puntos": 1.0,
        "bonus_velocidad": 1.5
    },
    "NORMAL": {
        "hechizos": ["IGNIS", "GLACIUS", "VENTUS", "TERRA", "LUMOS", "UMBRA"],
        "multiplicador_puntos": 1.5,
        "bonus_velocidad": 2.0
    },
    "DIFICIL": {
        "hechizos": ["IGNIS", "GLACIUS", "VENTUS", "TERRA", "LUMOS", "UMBRA", "AQUA", "AER"],
        "multiplicador_puntos": 2.0,
        "bonus_velocidad": 3.0
    }
}

# SISTEMA DE ELEMENTOS Y DEBILIDADES
DEBILIDADES = {
    "FUEGO": ["AGUA", "TIERRA"],
    "HIELO": ["FUEGO"],
    "VIENTO": ["TIERRA"],
    "TIERRA": ["VIENTO", "AGUA"],
    "LUZ": ["OSCURIDAD"],
    "OSCURIDAD": ["LUZ"],
    "AGUA": ["VIENTO"],
    "AIRE": ["FUEGO"]
}

RESISTENCIAS = {
    "FUEGO": ["VIENTO"],
    "HIELO": ["AGUA"],
    "VIENTO": ["AIRE"],
    "TIERRA": ["LUZ"],
    "LUZ": ["FUEGO"],
    "OSCURIDAD": ["TIERRA"],
    "AGUA": ["HIELO"],
    "AIRE": ["VIENTO"]
}

# Diccionario de hechizos
HECHIZOS = {
    "IGNIS": {
        "color_exterior": ROJO,
        "color_interior": NARANJA,
        "color_particulas": [ROJO, NARANJA, AMARILLO],
        "elemento": "FUEGO",
        "radio": 180,
        "costo_mana": 20,
        "dano": 30
    },
    "GLACIUS": {
        "color_exterior": AZUL,
        "color_interior": CELESTE,
        "color_particulas": [AZUL, CELESTE, BLANCO],
        "elemento": "HIELO",
        "radio": 180,
        "costo_mana": 15,
        "dano": 25
    },
    "VENTUS": {
        "color_exterior": VERDE_JUEGO,
        "color_interior": BLANCO,
        "color_particulas": [VERDE_JUEGO, BLANCO, CELESTE],
        "elemento": "VIENTO",
        "radio": 180,
        "costo_mana": 10,
        "dano": 20
    },
    "TERRA": {
        "color_exterior": (139, 69, 19),
        "color_interior": VERDE_JUEGO,
        "color_particulas": [(139, 69, 19), VERDE_JUEGO, AMARILLO],
        "elemento": "TIERRA",
        "radio": 180,
        "costo_mana": 25,
        "dano": 35
    },
    "LUMOS": {
        "color_exterior": AMARILLO,
        "color_interior": BLANCO,
        "color_particulas": [AMARILLO, BLANCO, (255, 255, 200)],
        "elemento": "LUZ",
        "radio": 180,
        "costo_mana": 18,
        "dano": 28
    },
    "UMBRA": {
        "color_exterior": PURPURA,
        "color_interior": (100, 50, 150),
        "color_particulas": [PURPURA, (100, 50, 150), (50, 0, 100)],
        "elemento": "OSCURIDAD",
        "radio": 180,
        "costo_mana": 22,
        "dano": 32
    },
    "AQUA": {
        "color_exterior": (0, 100, 200),
        "color_interior": CELESTE,
        "color_particulas": [(0, 100, 200), CELESTE, (100, 200, 255)],
        "elemento": "AGUA",
        "radio": 180,
        "costo_mana": 12,
        "dano": 22
    },
    "AER": {
        "color_exterior": (200, 230, 255),
        "color_interior": BLANCO,
        "color_particulas": [(200, 230, 255), BLANCO, (150, 200, 255)],
        "elemento": "AIRE",
        "radio": 180,
        "costo_mana": 8,
        "dano": 18
    }
}

# ============================================================
# juego/sistemas.py
"""
Sistemas del juego: PowerUps, Logros, Partículas, Combos
"""
import pygame
import time
import random
import math
from config import *

# SISTEMA DE POWER-UPS
class PowerUp:
    def __init__(self, tipo):
        self.tipo = tipo
        self.duracion = 300  # frames
        self.tiempo_inicio = 0
        self.activo = False
        
        if tipo == "DOBLE_DANO":
            self.nombre = "Dano Doble"
            self.color = ROJO
            self.icono = "X2"
        elif tipo == "REGENERACION":
            self.nombre = "Regeneracion"
            self.color = VERDE_VIDA
            self.icono = "HP"
        elif tipo == "MANA_INFINITO":
            self.nombre = "Mana Infinito"
            self.color = AZUL_MANA
            self.icono = "MP"
        elif tipo == "CRITICO":
            self.nombre = "Golpe Critico"
            self.color = ORO
            self.icono = "CR"
    
    def activar(self):
        self.activo = True
        self.tiempo_inicio = pygame.time.get_ticks()
    
    def actualizar(self):
        if self.activo:
            tiempo_transcurrido = pygame.time.get_ticks() - self.tiempo_inicio
            if tiempo_transcurrido >= self.duracion * 16.67:
                self.activo = False
                return False
        return self.activo
    
    def tiempo_restante(self):
        if not self.activo:
            return 0
        tiempo_transcurrido = pygame.time.get_ticks() - self.tiempo_inicio
        return max(0, (self.duracion * 16.67 - tiempo_transcurrido) / 1000)

# SISTEMA DE LOGROS
class SistemaLogros:
    def __init__(self):
        self.logros = {
            "PRIMERA_VICTORIA": {"nombre": "Primera Victoria", "desbloqueado": False, "descripcion": "Derrota tu primer enemigo"},
            "COMBO_5": {"nombre": "Combo Master", "desbloqueado": False, "descripcion": "Consigue un combo de 5"},
            "COMBO_10": {"nombre": "Combo Legendario", "desbloqueado": False, "descripcion": "Consigue un combo de 10"},
            "NIVEL_5": {"nombre": "Aprendiz", "desbloqueado": False, "descripcion": "Alcanza el nivel 5"},
            "NIVEL_10": {"nombre": "Maestro", "desbloqueado": False, "descripcion": "Alcanza el nivel 10"},
            "SUPER_EFECTIVO": {"nombre": "Estratega", "desbloqueado": False, "descripcion": "Usa un ataque super efectivo"},
            "ENEMIGO_10": {"nombre": "Cazador", "desbloqueado": False, "descripcion": "Derrota 10 enemigos"},
            "PUNTOS_1000": {"nombre": "Coleccionista", "desbloqueado": False, "descripcion": "Consigue 1000 puntos"}
        }
        self.logro_reciente = None
        self.tiempo_logro = 0
    
    def verificar_logro(self, tipo, valor=None):
        if tipo in self.logros and not self.logros[tipo]["desbloqueado"]:
            self.logros[tipo]["desbloqueado"] = True
            self.logro_reciente = self.logros[tipo]["nombre"]
            self.tiempo_logro = time.time()
            return True
        return False
    
    def dibujar_notificacion(self, superficie):
        if self.logro_reciente and time.time() - self.tiempo_logro < 3:
            x, y = WIDTH - 350, 200
            pygame.draw.rect(superficie, (50, 50, 50, 200), (x, y, 330, 80), border_radius=10)
            pygame.draw.rect(superficie, ORO, (x, y, 330, 80), 3, border_radius=10)
            
            texto_titulo = FONT_PEQUENA_JUEGO.render("LOGRO DESBLOQUEADO!", True, ORO)
            texto_logro = FONT_MEDIANA_JUEGO.render(self.logro_reciente, True, BLANCO)
            
            superficie.blit(texto_titulo, (x + 10, y + 10))
            superficie.blit(texto_logro, (x + 10, y + 40))

# SISTEMA AVANZADO DE PARTICULAS
class SistemaParticulasAvanzado:
    def __init__(self):
        self.particulas = []
        self.efectos_activos = []
    
    def crear_efecto_explosion(self, x, y, color_base, tipo_efecto, intensidad=1.0):
        particulas_nuevas = []
        num_particulas = int(50 * intensidad)
        
        for _ in range(num_particulas):
            angulo = random.uniform(0, 2 * math.pi)
            velocidad = random.uniform(2, 6) * intensidad
            vx = math.cos(angulo) * velocidad
            vy = math.sin(angulo) * velocidad
            
            nueva_particula = {
                'x': x, 'y': y, 'vx': vx, 'vy': vy,
                'color': color_base,
                'vida': 100,
                'tamano': random.randint(3, 8),
                'tipo': tipo_efecto,
                'rotacion': random.uniform(0, 360),
                'vel_rotacion': random.uniform(-5, 5)
            }
            particulas_nuevas.append(nueva_particula)
        
        self.particulas.extend(particulas_nuevas)
    
    def crear_efecto_aura(self, x, y, radio, color_base, duracion=180):
        self.efectos_activos.append({
            'tipo': 'aura',
            'x': x, 'y': y, 'radio': radio,
            'color_base': color_base,
            'duracion': duracion,
            'tiempo_inicio': time.time()
        })
    
    def crear_efecto_remolino(self, x, y, radio, color_base, duracion=120):
        self.efectos_activos.append({
            'tipo': 'remolino',
            'x': x, 'y': y, 'radio': radio,
            'color_base': color_base,
            'duracion': duracion,
            'tiempo_inicio': time.time(),
            'angulo': 0
        })
    
    def actualizar(self):
        nuevas_particulas = []
        for p in self.particulas:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['rotacion'] += p['vel_rotacion']
            p['vida'] -= 2
            
            if p['tipo'] == 'fuego':
                p['vy'] -= 0.1
                p['tamano'] = max(1, p['tamano'] + random.uniform(-0.2, 0.2))
            elif p['tipo'] == 'hielo':
                p['vx'] *= 0.97
                p['vy'] *= 0.97
            
            if p['vida'] > 0:
                nuevas_particulas.append(p)
        
        self.particulas = nuevas_particulas
        
        efectos_actualizados = []
        for efecto in self.efectos_activos:
            tiempo_transcurrido = time.time() - efecto['tiempo_inicio']
            if tiempo_transcurrido * 60 < efecto['duracion']:
                
                if efecto['tipo'] == 'aura':
                    angulo = random.uniform(0, 2 * math.pi)
                    distancia = random.uniform(efecto['radio'] * 0.7, efecto['radio'] * 1.3)
                    px = efecto['x'] + math.cos(angulo) * distancia
                    py = efecto['y'] + math.sin(angulo) * distancia
                    
                    self.particulas.append({
                        'x': px, 'y': py, 'vx': 0, 'vy': 0,
                        'color': efecto['color_base'],
                        'vida': 60, 'tamano': random.uniform(1.5, 3),
                        'tipo': 'aura', 'rotacion': 0, 'vel_rotacion': 0
                    })
                
                elif efecto['tipo'] == 'remolino':
                    efecto['angulo'] += 0.3
                    radio_progresivo = efecto['radio'] * (tiempo_transcurrido * 60 / efecto['duracion'])
                    
                    for i in range(2):
                        angulo = efecto['angulo'] + (i * math.pi)
                        px = efecto['x'] + math.cos(angulo) * radio_progresivo
                        py = efecto['y'] + math.sin(angulo) * radio_progresivo
                        
                        self.particulas.append({
                            'x': px, 'y': py, 'vx': 0, 'vy': 0,
                            'color': efecto['color_base'],
                            'vida': 90, 'tamano': random.uniform(2, 4),
                            'tipo': 'remolino', 'rotacion': 0, 'vel_rotacion': 0
                        })
                
                efectos_actualizados.append(efecto)
        
        self.efectos_activos = efectos_actualizados
    
    def dibujar(self, superficie):
        for p in self.particulas:
            alpha = int(255 * (p['vida'] / 100))
            color_con_alpha = (*p['color'], alpha)
            
            surf = pygame.Surface((p['tamano'] * 2, p['tamano'] * 2), pygame.SRCALPHA)
            
            if p['tipo'] in ['fuego', 'magia']:
                pygame.draw.circle(surf, color_con_alpha, (p['tamano'], p['tamano']), p['tamano'])
            elif p['tipo'] == 'hielo':
                puntos = [
                    (p['tamano'], 0),
                    (p['tamano'] * 2, p['tamano']),
                    (p['tamano'], p['tamano'] * 2),
                    (0, p['tamano'])
                ]
                pygame.draw.polygon(surf, color_con_alpha, puntos)
            else:
                pygame.draw.circle(surf, color_con_alpha, (p['tamano'], p['tamano']), p['tamano'])
            
            if p['rotacion'] != 0:
                surf = pygame.transform.rotate(surf, p['rotacion'])
            
            rect = surf.get_rect(center=(p['x'], p['y']))
            superficie.blit(surf, rect)

# SISTEMA DE COMBOS
class SistemaCombos:
    def __init__(self):
        self.combo_actual = 0
        self.max_combo = 0
        self.multiplicador_combo = 1.0
        self.tiempo_ultimo_acierto = 0
        self.ventana_combo = 5.0
        
    def registrar_acierto(self, tiempo_actual):
        if tiempo_actual - self.tiempo_ultimo_acierto <= self.ventana_combo:
            self.combo_actual += 1
        else:
            self.combo_actual = 1
            
        self.tiempo_ultimo_acierto = tiempo_actual
        self.max_combo = max(self.max_combo, self.combo_actual)
        self.actualizar_multiplicador()
        return self.combo_actual
    
    def actualizar_multiplicador(self):
        if self.combo_actual >= 10:
            self.multiplicador_combo = 3.0
        elif self.combo_actual >= 5:
            self.multiplicador_combo = 2.0
        elif self.combo_actual >= 3:
            self.multiplicador_combo = 1.5
        else:
            self.multiplicador_combo = 1.0
    
    def reiniciar_combo(self):
        self.combo_actual = 0
        self.multiplicador_combo = 1.0
    
    def tiempo_restante_combo(self, tiempo_actual):
        return max(0, self.ventana_combo - (tiempo_actual - self.tiempo_ultimo_acierto))

# ============================================================
# juego/entidades.py
"""
Clases Jugador y Enemigo
"""
import random
from juego.sistemas import SistemaCombos, PowerUp
from juego.constantes_juego import DEBILIDADES, RESISTENCIAS

# CLASE JUGADOR
class Jugador:
    def __init__(self):
        self.vida_maxima = 100
        self.vida_actual = 100
        self.mana_maximo = 100
        self.mana_actual = 100
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente_nivel = 100
        self.puntos = 0
        self.combos = SistemaCombos()
        self.powerups = []
        self.enemigos_derrotados = 0
    
    def usar_mana(self, cantidad):
        for powerup in self.powerups:
            if powerup.tipo == "MANA_INFINITO" and powerup.activo:
                return True
        
        if self.mana_actual >= cantidad:
            self.mana_actual -= cantidad
            return True
        return False
    
    def recibir_dano(self, dano):
        self.vida_actual = max(0, self.vida_actual - dano)
        return self.vida_actual > 0
    
    def regenerar_mana(self, cantidad):
        self.mana_actual = min(self.mana_maximo, self.mana_actual + cantidad)
    
    def curar(self, cantidad):
        self.vida_actual = min(self.vida_maxima, self.vida_actual + cantidad)
    
    def ganar_experiencia(self, exp):
        self.experiencia += exp
        if self.experiencia >= self.experiencia_siguiente_nivel:
            return self.subir_nivel()
        return None
    
    def subir_nivel(self):
        self.nivel += 1
        self.experiencia = 0
        self.experiencia_siguiente_nivel = int(self.experiencia_siguiente_nivel * 1.5)
        self.vida_maxima += 20
        self.vida_actual = self.vida_maxima
        self.mana_maximo += 15
        self.mana_actual = self.mana_maximo
        return f"Nivel {self.nivel} alcanzado!"
    
    def agregar_puntos(self, puntos_base, velocidad, multiplicador_dificultad):
        puntos_velocidad = puntos_base * (velocidad * multiplicador_dificultad)
        puntos_totales = (puntos_base + puntos_velocidad) * self.combos.multiplicador_combo * multiplicador_dificultad
        self.puntos += int(puntos_totales)
        return int(puntos_totales)
    
    def actualizar_powerups(self):
        self.powerups = [p for p in self.powerups if p.actualizar()]
    
    def agregar_powerup(self, tipo):
        nuevo_powerup = PowerUp(tipo)
        nuevo_powerup.activar()
        self.powerups.append(nuevo_powerup)

# CLASE ENEMIGO
class Enemigo:
    def __init__(self, nivel):
        self.nivel = nivel
        self.vida_maxima = 50 + (nivel * 10)
        self.vida_actual = self.vida_maxima
        self.ataque_base = 10 + (nivel * 2)
        
        elementos_posibles = ["FUEGO", "HIELO", "VIENTO", "TIERRA", "LUZ", "OSCURIDAD", "AGUA", "AIRE"]
        self.elemento = random.choice(elementos_posibles)
        
        colores_elemento = {
            "FUEGO": (255, 50, 50), "HIELO": (50, 150, 255), "VIENTO": (50, 200, 100), 
            "TIERRA": (139, 69, 19), "LUZ": (255, 255, 100), "OSCURIDAD": (180, 70, 200), 
            "AGUA": (0, 100, 200), "AIRE": (200, 230, 255)
        }
        self.color = colores_elemento.get(self.elemento, (255, 255, 255))
    
    def recibir_dano(self, dano, elemento_ataque):
        multiplicador = 1.0
        
        if elemento_ataque in DEBILIDADES.get(self.elemento, []):
            multiplicador = 2.0
        elif elemento_ataque in RESISTENCIAS.get(self.elemento, []):
            multiplicador = 0.5
        
        dano_final = int(dano * multiplicador)
        self.vida_actual = max(0, self.vida_actual - dano_final)
        
        return self.vida_actual > 0, multiplicador, dano_final
    
    def atacar(self):
        return self.ataque_base + random.randint(-5, 5)

# ============================================================
# juego/juego_principal.py
"""
Clase principal del juego
"""
import pygame
import time
import math
import random
from config import *
from estados import ESTADO_MENU_PRINCIPAL
from juego.constantes_juego import DIFICULTADES, HECHIZOS, DEBILIDADES
from juego.sistemas import SistemaParticulasAvanzado, SistemaLogros, PowerUp
from juego.entidades import Jugador, Enemigo

class JuegoMagia:
    def __init__(self, dificultad="NORMAL"):
        self.dificultad = dificultad
        self.config_dificultad = DIFICULTADES[dificultad]
        self.jugador = Jugador()
        self.enemigo = Enemigo(1)
        self.texto_actual = ""
        self.hechizo_objetivo = self.obtener_hechizo_aleatorio()
        self.sistema_particulas = SistemaParticulasAvanzado()
        self.sistema_logros = SistemaLogros()
        self.progreso_dibujo = 0
        self.angulo_rotacion = 0
        self.tiempo_inicio = time.time()
        self.estado = "escribiendo"
        self.tiempo_efecto = 0
        self.mensaje_experiencia = ""
        self.tiempo_mensaje = 0
        self.regeneracion_mana = 0
        self.tiempo_hechizo = 0
        self.mensaje_efectividad = ""
        self.color_efectividad = BLANCO
    
    def obtener_hechizo_aleatorio(self):
        return random.choice(self.config_dificultad["hechizos"])
    
    def lanzar_efectos_hechizo(self, hechizo, x, y, efectividad=1.0):
        config = HECHIZOS[hechizo]
        intensidad = 2.0 * efectividad
        
        self.sistema_particulas.crear_efecto_explosion(x, y, config["color_interior"], "magia", intensidad)
        
        if hechizo == "IGNIS":
            self.sistema_particulas.crear_efecto_explosion(x, y, NARANJA, "fuego", 1.5 * efectividad)
            self.sistema_particulas.crear_efecto_aura(x, y, 100, ROJO, int(90 * efectividad))
        elif hechizo == "GLACIUS":
            self.sistema_particulas.crear_efecto_explosion(x, y, CELESTE, "hielo", 1.5 * efectividad)
            self.sistema_particulas.crear_efecto_remolino(x, y, 80, AZUL, int(120 * efectividad))
        elif hechizo == "VENTUS":
            self.sistema_particulas.crear_efecto_remolino(x, y, 120, VERDE_JUEGO, int(100 * efectividad))
        elif hechizo == "TERRA":
            self.sistema_particulas.crear_efecto_aura(x, y, 120, (139, 69, 19), int(150 * efectividad))
        
        if self.jugador.combos.combo_actual >= 5:
            self.sistema_particulas.crear_efecto_explosion(x, y, AMARILLO, "magia", 1.5)
            self.sistema_particulas.crear_efecto_aura(x, y, 150, PURPURA, 60)
    
    def otorgar_powerup_aleatorio(self):
        if random.random() < 0.3:
            tipos = ["DOBLE_DANO", "REGENERACION", "MANA_INFINITO", "CRITICO"]
            tipo_elegido = random.choice(tipos)
            self.jugador.agregar_powerup(tipo_elegido)
            return tipo_elegido
        return None
    
    def dibujar_barras_rpg(self, superficie):
        ancho_barra = 300
        alto_barra = 20
        x = 50
        y = 20
        
        # Barra de vida
        pygame.draw.rect(superficie, GRIS, (x, y, ancho_barra, alto_barra))
        vida_ancho = (self.jugador.vida_actual / self.jugador.vida_maxima) * ancho_barra
        pygame.draw.rect(superficie, VERDE_VIDA, (x, y, vida_ancho, alto_barra))
        texto_vida = FONT_PEQUENA_JUEGO.render(f"Vida: {self.jugador.vida_actual}/{self.jugador.vida_maxima}", True, BLANCO)
        superficie.blit(texto_vida, (x, y + 25))
        
        # Barra de mana
        y_mana = 60
        pygame.draw.rect(superficie, GRIS, (x, y_mana, ancho_barra, alto_barra))
        mana_ancho = (self.jugador.mana_actual / self.jugador.mana_maximo) * ancho_barra
        pygame.draw.rect(superficie, AZUL_MANA, (x, y_mana, mana_ancho, alto_barra))
        texto_mana = FONT_PEQUENA_JUEGO.render(f"Mana: {self.jugador.mana_actual}/{self.jugador.mana_maximo}", True, BLANCO)
        superficie.blit(texto_mana, (x, y_mana + 25))
        
        # Información del jugador
        texto_nivel = FONT_PEQUENA_JUEGO.render(f"Nivel: {self.jugador.nivel}", True, AMARILLO)
        superficie.blit(texto_nivel, (x, y_mana + 50))
        texto_exp = FONT_PEQUENA_JUEGO.render(f"EXP: {self.jugador.experiencia}/{self.jugador.experiencia_siguiente_nivel}", True, AMARILLO)
        superficie.blit(texto_exp, (x, y_mana + 75))
        texto_puntos = FONT_PEQUENA_JUEGO.render(f"Puntos: {self.jugador.puntos}", True, AMARILLO)
        superficie.blit(texto_puntos, (x, y_mana + 100))
        texto_enemigos = FONT_MINI.render(f"Enemigos: {self.jugador.enemigos_derrotados}", True, BLANCO)
        superficie.blit(texto_enemigos, (x, y_mana + 125))
        
        # Barra de vida del enemigo
        x_enemigo = WIDTH - 350
        pygame.draw.rect(superficie, GRIS, (x_enemigo, y, ancho_barra, alto_barra))
        vida_enemigo_ancho = (self.enemigo.vida_actual / self.enemigo.vida_maxima) * ancho_barra
        pygame.draw.rect(superficie, ROJO, (x_enemigo, y, vida_enemigo_ancho, alto_barra))
        
        # Información del enemigo
        texto_enemigo = FONT_PEQUENA_JUEGO.render(f"Enemigo Nv.{self.enemigo.nivel}", True, BLANCO)
        superficie.blit(texto_enemigo, (x_enemigo, y + 25))
        
        texto_elemento = FONT_PEQUENA_JUEGO.render(f"Elemento: {self.enemigo.elemento}", True, self.enemigo.color)
        superficie.blit(texto_elemento, (x_enemigo, y + 50))
        
        # Mostrar debilidades del enemigo
        if self.enemigo.elemento in DEBILIDADES:
            debilidades_str = ", ".join(DEBILIDADES[self.enemigo.elemento])
            texto_debil = FONT_MINI.render(f"Debil a: {debilidades_str}", True, VERDE_JUEGO)
            superficie.blit(texto_debil, (x_enemigo, y + 75))
    
    def dibujar_powerups_activos(self, superficie):
        if not self.jugador.powerups:
            return
        
        x_inicio = 50
        y_inicio = 200
        
        for i, powerup in enumerate(self.jugador.powerups):
            if powerup.activo:
                y = y_inicio + (i * 60)
                
                pygame.draw.rect(superficie, (50, 50, 50, 180), (x_inicio, y, 200, 50), border_radius=8)
                pygame.draw.rect(superficie, powerup.color, (x_inicio, y, 200, 50), 2, border_radius=8)
                
                texto_icono = FONT_MEDIANA_JUEGO.render(powerup.icono, True, powerup.color)
                superficie.blit(texto_icono, (x_inicio + 10, y + 8))
                
                texto_nombre = FONT_MINI.render(powerup.nombre, True, BLANCO)
                superficie.blit(texto_nombre, (x_inicio + 50, y + 10))
                
                tiempo_restante = powerup.tiempo_restante()
                progreso = tiempo_restante / (powerup.duracion * 16.67 / 1000)
                
                barra_ancho = 140
                pygame.draw.rect(superficie, GRIS, (x_inicio + 50, y + 30, barra_ancho, 8))
                pygame.draw.rect(superficie, powerup.color, (x_inicio + 50, y + 30, int(barra_ancho * progreso), 8))
    
    def dibujar_barra_progreso_hechizo(self, superficie):
        ancho_barra = 400
        alto_barra = 15
        x = WIDTH // 2 - ancho_barra // 2
        y = HEIGHT - 50
        
        pygame.draw.rect(superficie, GRIS, (x, y, ancho_barra, alto_barra))
        progreso_ancho = int(ancho_barra * self.progreso_dibujo)
        if self.progreso_dibujo > 0:
            color_progreso = VERDE_JUEGO if self.progreso_dibujo == 1.0 else AZUL
            pygame.draw.rect(superficie, color_progreso, (x, y, progreso_ancho, alto_barra))
        
        pygame.draw.rect(superficie, BLANCO, (x, y, ancho_barra, alto_barra), 2)
        texto_progreso = FONT_PEQUENA_JUEGO.render(f"{int(self.progreso_dibujo * 100)}%", True, BLANCO)
        superficie.blit(texto_progreso, (x + ancho_barra + 10, y - 2))
    
    def dibujar_info_combo(self, superficie):
        if self.jugador.combos.combo_actual > 0:
            x = WIDTH - 200
            y = 100
            
            pygame.draw.rect(superficie, (50, 50, 50, 180), (x, y, 180, 80), border_radius=10)
            texto_combo = FONT_MEDIANA_JUEGO.render(f"COMBO x{self.jugador.combos.combo_actual}", True, NARANJA_COMBO)
            superficie.blit(texto_combo, (x + 20, y + 15))
            
            texto_multiplicador = FONT_PEQUENA_JUEGO.render(f"Multi: {self.jugador.combos.multiplicador_combo}x", True, AMARILLO)
            superficie.blit(texto_multiplicador, (x + 20, y + 45))
            
            tiempo_restante = self.jugador.combos.tiempo_restante_combo(time.time())
            progreso_tiempo = tiempo_restante / self.jugador.combos.ventana_combo
            
            pygame.draw.rect(superficie, GRIS, (x + 20, y + 65, 140, 8))
            if progreso_tiempo > 0:
                pygame.draw.rect(superficie, VERDE_JUEGO, (x + 20, y + 65, int(140 * progreso_tiempo), 8))
    
    def dibujar_info_dificultad(self, superficie):
        texto_dificultad = FONT_PEQUENA_JUEGO.render(f"Dificultad: {self.dificultad}", True, BLANCO)
        superficie.blit(texto_dificultad, (WIDTH - 220, 20))
        texto_multiplicador = FONT_PEQUENA_JUEGO.render(f"Multi: {self.config_dificultad['multiplicador_puntos']}x", True, AMARILLO)
        superficie.blit(texto_multiplicador, (WIDTH - 220, 45))
    
    def dibujar_circulo_progresivo(self, superficie, hechizo, progreso):
        config = HECHIZOS[hechizo]
        centro_x, centro_y = WIDTH // 2, HEIGHT // 2
        
        angulo_final = 2 * math.pi * progreso
        puntos = []
        for i in range(int(angulo_final * 30) + 1):
            angulo = i / 30
            x = centro_x + config["radio"] * math.cos(angulo - math.pi/2)
            y = centro_y + config["radio"] * math.sin(angulo - math.pi/2)
            puntos.append((x, y))
        
        if len(puntos) > 1:
            pygame.draw.lines(superficie, config["color_exterior"], False, puntos, 4)
        
        if progreso > 0.5:
            radio_interior = config["radio"] * 0.6
            progreso_interior = (progreso - 0.5) * 2
            
            puntos_interior = []
            for i in range(int(progreso_interior * math.pi * 20) + 1):
                angulo = i / 20
                x = centro_x + radio_interior * math.cos(angulo - math.pi/2)
                y = centro_y + radio_interior * math.sin(angulo - math.pi/2)
                puntos_interior.append((x, y))
            
            if len(puntos_interior) > 1:
                pygame.draw.lines(superficie, config["color_interior"], False, puntos_interior, 2)
        
        if progreso > 0.8:
            simbolo_size = int(80 * min(1, (progreso - 0.8) * 5))
            if simbolo_size > 0:
                simbolo_text = self.obtener_simbolo(hechizo)
                texto = FONT_GRANDE.render(simbolo_text, True, config["color_interior"])
                rect = texto.get_rect(center=(centro_x, centro_y))
                superficie.blit(texto, rect)
        
        return centro_x, centro_y
    
    def obtener_simbolo(self, hechizo):
        simbolos = {
            "IGNIS": "*", "GLACIUS": "+", "VENTUS": "~", "TERRA": "#",
            "LUMOS": "o", "UMBRA": "@", "AQUA": "=", "AER": "-"
        }
        return simbolos.get(hechizo, "*")
    
    def actualizar(self, eventos):
        # Actualizar power-ups
        self.jugador.actualizar_powerups()
        
        # Regenerar mana
        self.regeneracion_mana += 1
        if self.regeneracion_mana >= 60:
            self.jugador.regenerar_mana(2)
            self.regeneracion_mana = 0
        
        # Power-up de regeneración
        for powerup in self.jugador.powerups:
            if powerup.tipo == "REGENERACION" and powerup.activo:
                if self.regeneracion_mana % 30 == 0:
                    self.jugador.curar(1)
        
        # Verificar si se perdió el combo
        if self.jugador.combos.combo_actual > 0:
            if self.jugador.combos.tiempo_restante_combo(time.time()) <= 0:
                self.jugador.combos.reiniciar_combo()
        
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if self.estado == "escribiendo":
                    if evento.key == pygame.K_RETURN:
                        tiempo_fin = time.time()
                        velocidad = max(0.1, 10 / (tiempo_fin - self.tiempo_inicio))
                        
                        if self.texto_actual.upper() == self.hechizo_objetivo:
                            config = HECHIZOS[self.hechizo_objetivo]
                            
                            if self.jugador.usar_mana(config["costo_mana"]):
                                combo = self.jugador.combos.registrar_acierto(time.time())
                                
                                if combo == 5:
                                    self.sistema_logros.verificar_logro("COMBO_5")
                                elif combo == 10:
                                    self.sistema_logros.verificar_logro("COMBO_10")
                                
                                puntos_base = 100
                                puntos_ganados = self.jugador.agregar_puntos(
                                    puntos_base, 
                                    velocidad, 
                                    self.config_dificultad["bonus_velocidad"]
                                )
                                
                                if self.jugador.puntos >= 1000:
                                    self.sistema_logros.verificar_logro("PUNTOS_1000")
                                
                                dano = config["dano"]
                                
                                for powerup in self.jugador.powerups:
                                    if powerup.tipo == "DOBLE_DANO" and powerup.activo:
                                        dano *= 2
                                    elif powerup.tipo == "CRITICO" and powerup.activo:
                                        if random.random() < 0.5:
                                            dano = int(dano * 2.5)
                                
                                dano = int(dano * self.jugador.combos.multiplicador_combo)
                                
                                elemento_ataque = config["elemento"]
                                enemigo_vive, efectividad, dano_final = self.enemigo.recibir_dano(dano, elemento_ataque)
                                
                                if efectividad > 1.0:
                                    self.mensaje_efectividad = "SUPER EFECTIVO!"
                                    self.color_efectividad = VERDE_JUEGO
                                    self.sistema_logros.verificar_logro("SUPER_EFECTIVO")
                                elif efectividad < 1.0:
                                    self.mensaje_efectividad = "No muy efectivo..."
                                    self.color_efectividad = GRIS
                                else:
                                    self.mensaje_efectividad = ""
                                
                                centro_x, centro_y = WIDTH // 2, HEIGHT // 2
                                self.lanzar_efectos_hechizo(self.hechizo_objetivo, centro_x, centro_y, efectividad)
                                
                                self.estado = "exito"
                                self.tiempo_efecto = time.time()
                                
                                if not enemigo_vive:
                                    self.jugador.enemigos_derrotados += 1
                                    
                                    if self.jugador.enemigos_derrotados == 1:
                                        self.sistema_logros.verificar_logro("PRIMERA_VICTORIA")
                                    if self.jugador.enemigos_derrotados >= 10:
                                        self.sistema_logros.verificar_logro("ENEMIGO_10")
                                    
                                    exp_ganada = self.enemigo.nivel * 25
                                    nivel_up = self.jugador.ganar_experiencia(exp_ganada)
                                    
                                    if self.jugador.nivel >= 5:
                                        self.sistema_logros.verificar_logro("NIVEL_5")
                                    if self.jugador.nivel >= 10:
                                        self.sistema_logros.verificar_logro("NIVEL_10")
                                    
                                    self.mensaje_experiencia = f"Enemigo derrotado! +{exp_ganada} EXP | +{puntos_ganados} pts"
                                    if nivel_up:
                                        self.mensaje_experiencia += f" | {nivel_up}"
                                    
                                    powerup_obtenido = self.otorgar_powerup_aleatorio()
                                    if powerup_obtenido:
                                        powerup_obj = [p for p in self.jugador.powerups if p.tipo == powerup_obtenido][-1]
                                        self.mensaje_experiencia += f" | {powerup_obj.nombre}!"
                                    
                                    self.tiempo_mensaje = time.time()
                                    self.enemigo = Enemigo(self.enemigo.nivel + 1)
                                else:
                                    dano_enemigo = self.enemigo.atacar()
                                    if not self.jugador.recibir_dano(dano_enemigo):
                                        self.estado = "game_over"
                                    else:
                                        self.mensaje_experiencia = f"{dano_final} de dano! ({efectividad}x) | Recibes {dano_enemigo}"
                                        if combo >= 3:
                                            self.mensaje_experiencia += f" | Combo x{combo}!"
                                        self.tiempo_mensaje = time.time()
                                
                                self.jugador.ganar_experiencia(10)
                            else:
                                self.estado = "sin_mana"
                                self.tiempo_efecto = time.time()
                        else:
                            self.jugador.combos.reiniciar_combo()
                            self.estado = "error"
                            self.tiempo_efecto = time.time()
                        self.texto_actual = ""
                    elif evento.key == pygame.K_BACKSPACE:
                        self.texto_actual = self.texto_actual[:-1]
                    else:
                        if len(self.texto_actual) < 20:
                            self.texto_actual += evento.unicode
                            if len(self.texto_actual) == 1:
                                self.tiempo_inicio = time.time()
                    
                    self.progreso_dibujo = min(len(self.texto_actual) / len(self.hechizo_objetivo), 1.0)
        
        self.sistema_particulas.actualizar()
        self.angulo_rotacion += 0.02
        
        if self.estado in ["exito", "error", "sin_mana"]:
            if time.time() - self.tiempo_efecto > 2:
                self.estado = "escribiendo"
                self.hechizo_objetivo = self.obtener_hechizo_aleatorio()
                self.progreso_dibujo = 0
                self.tiempo_inicio = time.time()
                self.mensaje_efectividad = ""
    
    def dibujar(self, superficie):
        superficie.fill(NEGRO)
        
        self.sistema_particulas.dibujar(superficie)
        
        centro_x, centro_y = self.dibujar_circulo_progresivo(superficie, self.hechizo_objetivo, self.progreso_dibujo)
        
        self.dibujar_barras_rpg(superficie)
        self.dibujar_barra_progreso_hechizo(superficie)
        self.dibujar_info_combo(superficie)
        self.dibujar_info_dificultad(superficie)
        self.dibujar_powerups_activos(superficie)
        
        self.sistema_logros.dibujar_notificacion(superficie)
        
        config = HECHIZOS[self.hechizo_objetivo]
        texto_costo = FONT_PEQUENA_JUEGO.render(f"Costo: {config['costo_mana']} mana | Dano: {config['dano']} | Elemento: {config['elemento']}", True, BLANCO)
        superficie.blit(texto_costo, (WIDTH // 2 - texto_costo.get_width() // 2, 150))
        
        texto_instruccion = FONT_MEDIANA_JUEGO.render(f"Escribe: {self.hechizo_objetivo}", True, BLANCO)
        superficie.blit(texto_instruccion, (WIDTH // 2 - texto_instruccion.get_width() // 2, 50))
        
        texto_entrada = FONT_GRANDE.render(self.texto_actual, True, BLANCO)
        superficie.blit(texto_entrada, (WIDTH // 2 - texto_entrada.get_width() // 2, 100))
        
        if self.estado == "exito":
            exito_text = FONT_GRANDE.render("HECHIZO EXITOSO!", True, VERDE_JUEGO)
            superficie.blit(exito_text, (WIDTH // 2 - exito_text.get_width() // 2, HEIGHT - 150))
            
            if self.mensaje_efectividad:
                efectividad_text = FONT_MEDIANA_JUEGO.render(self.mensaje_efectividad, True, self.color_efectividad)
                superficie.blit(efectividad_text, (WIDTH // 2 - efectividad_text.get_width() // 2, HEIGHT - 110))
        elif self.estado == "error":
            error_text = FONT_GRANDE.render("HECHIZO FALLADO", True, ROJO)
            superficie.blit(error_text, (WIDTH // 2 - error_text.get_width() // 2, HEIGHT - 150))
        elif self.estado == "sin_mana":
            mana_text = FONT_GRANDE.render("MANA INSUFICIENTE!", True, AZUL)
            superficie.blit(mana_text, (WIDTH // 2 - mana_text.get_width() // 2, HEIGHT - 150))
        elif self.estado == "game_over":
            game_over_text = FONT_GRANDE.render("GAME OVER!", True, ROJO)
            superficie.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 50))
            
            stats_text = FONT_MEDIANA_JUEGO.render(f"Puntuacion final: {self.jugador.puntos}", True, AMARILLO)
            superficie.blit(stats_text, (WIDTH // 2 - stats_text.get_width() // 2, HEIGHT // 2))
            
            combo_text = FONT_MEDIANA_JUEGO.render(f"Combo maximo: {self.jugador.combos.max_combo}", True, NARANJA_COMBO)
            superficie.blit(combo_text, (WIDTH // 2 - combo_text.get_width() // 2, HEIGHT // 2 + 40))
            
            enemigos_text = FONT_MEDIANA_JUEGO.render(f"Enemigos derrotados: {self.jugador.enemigos_derrotados}", True, BLANCO)
            superficie.blit(enemigos_text, (WIDTH // 2 - enemigos_text.get_width() // 2, HEIGHT // 2 + 80))
            
            reinicio_text = FONT_PEQUENA_JUEGO.render("Presiona ESC para volver al menu", True, VERDE_JUEGO)
            superficie.blit(reinicio_text, (WIDTH // 2 - reinicio_text.get_width() // 2, HEIGHT // 2 + 120))
        
        if time.time() - self.tiempo_mensaje < 3 and self.mensaje_experiencia:
            exp_text = FONT_MEDIANA_JUEGO.render(self.mensaje_experiencia, True, AMARILLO)
            superficie.blit(exp_text, (WIDTH // 2 - exp_text.get_width() // 2, HEIGHT - 200))

# ============================================================
# pantallas/inicio.py
"""
Pantalla de inicio del juego
"""
import pygame
import time
from config import *
from estados import ESTADO_INICIO, ESTADO_MENU_PRINCIPAL

class PantallaInicio:
    def __init__(self):
        self.tiempo_inicio = time.time()
        self.parpadeo = True
        self.ultimo_parpadeo = time.time()
        
    def actualizar(self, eventos):
        tiempo_actual = time.time()
        
        if tiempo_actual - self.ultimo_parpadeo > 0.8:
            self.parpadeo = not self.parpadeo
            self.ultimo_parpadeo = tiempo_actual
        
        for evento in eventos:
            if evento.type == pygame.KEYDOWN or evento.type == pygame.MOUSEBUTTONDOWN:
                return ESTADO_MENU_PRINCIPAL
        
        if tiempo_actual - self.tiempo_inicio > 5:
            return ESTADO_MENU_PRINCIPAL
            
        return ESTADO_INICIO
    
    def dibujar(self, superficie):
        superficie.fill(GRIS_CLARO)
        
        titulo = FONT_TITULO_GRANDE.render("Maho no tsue", True, ROJO_MENU)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, HEIGHT // 3 - 20))
        
        subtitulo = FONT_TITULO_MEDIANA.render("Minarai no boken", True, ROJO_MENU)
        superficie.blit(subtitulo, (WIDTH // 2 - subtitulo.get_width() // 2, HEIGHT // 3 + 60))
        
        if self.parpadeo:
            texto_continuar = FONT_PEQUENA.render("Toca la pantalla o haz click para iniciar", True, NEGRO)
            superficie.blit(texto_continuar, (WIDTH // 2 - texto_continuar.get_width() // 2, HEIGHT * 2 // 3))

# ============================================================
# pantallas/menu_principal.py
"""
Menú principal del juego
"""
import pygame
import sys
from config import *
from estados import ESTADO_MENU_PRINCIPAL, ESTADO_OPCIONES, ESTADO_SELECCION_DIFICULTAD

class MenuPrincipal:
    def __init__(self):
        self.opciones = ["Nueva Partida", "Opciones"]
        self.opcion_seleccionada = 0
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.opcion_seleccionada = (self.opcion_seleccionada - 1) % len(self.opciones)
                elif evento.key == pygame.K_DOWN:
                    self.opcion_seleccionada = (self.opcion_seleccionada + 1) % len(self.opciones)
                elif evento.key == pygame.K_RETURN:
                    return self.seleccionar_opcion()
                    
            elif evento.type == pygame.MOUSEMOTION:
                x, y = evento.pos
                for i, opcion_rect in enumerate(self.obtener_rects_opciones()):
                    if opcion_rect.collidepoint(x, y):
                        self.opcion_seleccionada = i
                        
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = evento.pos
                for i, opcion_rect in enumerate(self.obtener_rects_opciones()):
                    if opcion_rect.collidepoint(x, y):
                        self.opcion_seleccionada = i
                        return self.seleccionar_opcion()
        
        return ESTADO_MENU_PRINCIPAL
    
    def seleccionar_opcion(self):
        opcion = self.opciones[self.opcion_seleccionada]
        if opcion == "Nueva Partida":
            return ESTADO_SELECCION_DIFICULTAD
        elif opcion == "Opciones":
            return ESTADO_OPCIONES
        return ESTADO_MENU_PRINCIPAL
    
    def obtener_rects_opciones(self):
        rects = []
        y_base = HEIGHT // 2 + 50
        for i in range(len(self.opciones)):
            rect = pygame.Rect(WIDTH // 2 - 120, y_base + i * 80, 240, 60)
            rects.append(rect)
        return rects
    
    def dibujar(self, superficie):
        superficie.fill(GRIS_CLARO)
        
        titulo = FONT_TITULO_GRANDE.render("Maho no tsue", True, ROJO_MENU)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))
        
        subtitulo = FONT_MEDIANA.render("Minarai no boken", True, ROJO_MENU)
        superficie.blit(subtitulo, (WIDTH // 2 - subtitulo.get_width() // 2, 170))
        
        y_pos = HEIGHT // 2 + 50
        for i, opcion in enumerate(self.opciones):
            opcion_rect = pygame.Rect(WIDTH // 2 - 120, y_pos + i * 80, 240, 60)
            
            color_boton = VERDE_OSCURO if i == self.opcion_seleccionada else VERDE
            
            pygame.draw.rect(superficie, color_boton, opcion_rect)
            
            texto_opcion = FONT_MEDIANA.render(opcion, True, BLANCO)
            superficie.blit(texto_opcion, (WIDTH // 2 - texto_opcion.get_width() // 2, y_pos + i * 80 + 15))

# ============================================================
# pantallas/menu_opciones.py
"""
Menú de opciones
"""
import pygame
from config import *
from estados import *

class MenuOpciones:
    def __init__(self):
        self.opciones = ["Ajustes", "Instrucciones", "Creditos"]
        self.opcion_seleccionada = 0
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.opcion_seleccionada = (self.opcion_seleccionada - 1) % len(self.opciones)
                elif evento.key == pygame.K_DOWN:
                    self.opcion_seleccionada = (self.opcion_seleccionada + 1) % len(self.opciones)
                elif evento.key == pygame.K_RETURN:
                    return self.seleccionar_opcion()
                elif evento.key == pygame.K_ESCAPE:
                    return ESTADO_MENU_PRINCIPAL
                    
            elif evento.type == pygame.MOUSEMOTION:
                x, y = evento.pos
                boton_atras = pygame.Rect(20, 20, 80, 50)
                if boton_atras.collidepoint(x, y):
                    self.opcion_seleccionada = -1
                else:
                    for i, opcion_rect in enumerate(self.obtener_rects_opciones()):
                        if opcion_rect.collidepoint(x, y):
                            self.opcion_seleccionada = i
                        
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = evento.pos
                boton_atras = pygame.Rect(20, 20, 80, 50)
                if boton_atras.collidepoint(x, y):
                    return ESTADO_MENU_PRINCIPAL
                    
                for i, opcion_rect in enumerate(self.obtener_rects_opciones()):
                    if opcion_rect.collidepoint(x, y):
                        self.opcion_seleccionada = i
                        return self.seleccionar_opcion()
        
        return ESTADO_OPCIONES
    
    def seleccionar_opcion(self):
        opcion = self.opciones[self.opcion_seleccionada]
        if opcion == "Ajustes":
            return ESTADO_AJUSTES
        elif opcion == "Instrucciones":
            return ESTADO_INSTRUCCIONES
        elif opcion == "Creditos":
            return ESTADO_CREDITOS
        return ESTADO_OPCIONES
    
    def obtener_rects_opciones(self):
        rects = []
        y_base = HEIGHT // 2 - 50
        for i in range(len(self.opciones)):
            rect = pygame.Rect(WIDTH // 2 - 120, y_base + i * 90, 240, 70)
            rects.append(rect)
        return rects
    
    def dibujar(self, superficie):
        superficie.fill(BLANCO)
        
        boton_atras = pygame.Rect(20, 20, 80, 50)
        pygame.draw.rect(superficie, CYAN, boton_atras)
        texto_atras = FONT_PEQUENA.render("<-", True, BLANCO)
        superficie.blit(texto_atras, (45, 30))
        
        titulo = FONT_TITULO_MEDIANA.render("Opciones", True, NEGRO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))
        
        y_pos = HEIGHT // 2 - 50
        for i, opcion in enumerate(self.opciones):
            opcion_rect = pygame.Rect(WIDTH // 2 - 120, y_pos + i * 90, 240, 70)
            
            color_boton = VERDE_OSCURO if i == self.opcion_seleccionada else VERDE
            pygame.draw.rect(superficie, color_boton, opcion_rect)
            
            texto_opcion = FONT_MEDIANA.render(opcion, True, BLANCO)
            superficie.blit(texto_opcion, (WIDTH // 2 - texto_opcion.get_width() // 2, y_pos + i * 90 + 20))

# ============================================================
# pantallas/menu_ajustes.py
"""
Menú de ajustes del juego
"""
import pygame
from config import *
from estados import ESTADO_OPCIONES, ESTADO_AJUSTES

class MenuAjustes:
    def __init__(self):
        self.musica_on = True
        self.sonido_on = True
        self.idioma = "ES"
        self.opcion_seleccionada = 0
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return ESTADO_OPCIONES
                elif evento.key == pygame.K_RETURN:
                    if self.opcion_seleccionada == 0:
                        self.musica_on = not self.musica_on
                    elif self.opcion_seleccionada == 1:
                        self.sonido_on = not self.sonido_on
                        
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = evento.pos
                boton_atras = pygame.Rect(20, 20, 80, 50)
                if boton_atras.collidepoint(x, y):
                    return ESTADO_OPCIONES
                
                for i, rect in enumerate(self.obtener_rects_opciones()):
                    if rect.collidepoint(x, y):
                        if i == 0:
                            self.musica_on = not self.musica_on
                        elif i == 1:
                            self.sonido_on = not self.sonido_on
        
        return ESTADO_AJUSTES
    
    def obtener_rects_opciones(self):
        rects = []
        y_base = HEIGHT // 2 - 50
        for i in range(3):
            rect = pygame.Rect(WIDTH // 2 - 180, y_base + i * 80, 360, 60)
            rects.append(rect)
        return rects
    
    def dibujar(self, superficie):
        superficie.fill(BLANCO)
        
        boton_atras = pygame.Rect(20, 20, 80, 50)
        pygame.draw.rect(superficie, CYAN, boton_atras)
        texto_atras = FONT_PEQUENA.render("<-", True, BLANCO)
        superficie.blit(texto_atras, (45, 30))
        
        titulo = FONT_TITULO_MEDIANA.render("Opciones", True, NEGRO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))
        
        y_pos = HEIGHT // 2 - 50
        opciones = [
            ("Musica", "Encendida" if self.musica_on else "Apagada"),
            ("Sonido", "Encendida" if self.sonido_on else "Apagada"),
            ("Idioma", self.idioma)
        ]
        
        for i, (nombre, estado) in enumerate(opciones):
            rect = pygame.Rect(WIDTH // 2 - 180, y_pos + i * 80, 360, 60)
            pygame.draw.rect(superficie, VERDE, rect)
            
            texto_nombre = FONT_MEDIANA.render(nombre, True, BLANCO)
            texto_estado = FONT_MEDIANA.render(estado, True, BLANCO)
            
            superficie.blit(texto_nombre, (WIDTH // 2 - 150, y_pos + i * 80 + 15))
            superficie.blit(texto_estado, (WIDTH // 2 + 50, y_pos + i * 80 + 15))

# ============================================================
# pantallas/menu_dificultad.py
"""
Menú de selección de dificultad
"""
import pygame
from config import *
from estados import ESTADO_SELECCION_DIFICULTAD, ESTADO_JUGANDO, ESTADO_MENU_PRINCIPAL
from juego.constantes_juego import DIFICULTADES

class MenuSeleccionDificultad:
    def __init__(self):
        self.dificultades = [
            ("1. FACIL", "Hechizos: 4 | Multiplicador: 1.0 x", "FACIL"),
            ("2. NORMAL", "Hechizos: 6 | Multiplicador: 1.5 x", "NORMAL"),
            ("3. DIFICIL", "Hechizos: 8 | Multiplicador: 2.0 x", "DIFICIL")
        ]
        self.opcion_seleccionada = 0
        self.dificultad_elegida = None
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.opcion_seleccionada = (self.opcion_seleccionada - 1) % len(self.dificultades)
                elif evento.key == pygame.K_DOWN:
                    self.opcion_seleccionada = (self.opcion_seleccionada + 1) % len(self.dificultades)
                elif evento.key in [pygame.K_1, pygame.K_2, pygame.K_3]:
                    dificultad_map = {pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2}
                    self.opcion_seleccionada = dificultad_map[evento.key]
                    self.dificultad_elegida = self.dificultades[self.opcion_seleccionada][2]
                    return ESTADO_JUGANDO
                elif evento.key == pygame.K_RETURN:
                    self.dificultad_elegida = self.dificultades[self.opcion_seleccionada][2]
                    return ESTADO_JUGANDO
                elif evento.key == pygame.K_ESCAPE:
                    return ESTADO_MENU_PRINCIPAL
                    
            elif evento.type == pygame.MOUSEMOTION:
                x, y = evento.pos
                for i, rect in enumerate(self.obtener_rects_opciones()):
                    if rect.collidepoint(x, y):
                        self.opcion_seleccionada = i
                        
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = evento.pos
                for i, rect in enumerate(self.obtener_rects_opciones()):
                    if rect.collidepoint(x, y):
                        self.opcion_seleccionada = i
                        self.dificultad_elegida = self.dificultades[self.opcion_seleccionada][2]
                        return ESTADO_JUGANDO
        
        return ESTADO_SELECCION_DIFICULTAD
    
    def obtener_rects_opciones(self):
        rects = []
        y_base = HEIGHT // 2 - 80
        for i in range(len(self.dificultades)):
            rect = pygame.Rect(WIDTH // 2 - 250, y_base + i * 120, 500, 100)
            rects.append(rect)
        return rects
    
    def dibujar(self, superficie):
        superficie.fill(NEGRO)
        
        titulo = FONT_TITULO_MEDIANA.render("CIRCULOS MAGICOS RPG", True, DORADO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 80))
        
        subtitulo = FONT_MEDIANA.render("SELECCIONA DIFICULTAD", True, BLANCO)
        superficie.blit(subtitulo, (WIDTH // 2 - subtitulo.get_width() // 2, 140))
        
        y_pos = HEIGHT // 2 - 80
        for i, (nombre, detalles, _) in enumerate(self.dificultades):
            rect = pygame.Rect(WIDTH // 2 - 250, y_pos + i * 120, 500, 100)
            
            color_borde = DORADO if i == self.opcion_seleccionada else (100, 100, 100)
            
            pygame.draw.rect(superficie, (30, 30, 30), rect)
            pygame.draw.rect(superficie, color_borde, rect, 3)
            
            texto_nombre = FONT_MEDIANA.render(nombre, True, DORADO if i == self.opcion_seleccionada else BLANCO)
            texto_detalles = FONT_PEQUENA.render(detalles, True, DORADO if i == self.opcion_seleccionada else BLANCO)
            
            superficie.blit(texto_nombre, (WIDTH // 2 - texto_nombre.get_width() // 2, y_pos + i * 120 + 25))
            superficie.blit(texto_detalles, (WIDTH // 2 - texto_detalles.get_width() // 2, y_pos + i * 120 + 60))
        
        instrucciones = FONT_MUY_PEQUENA.render("Presiona 1, 2 o 3 para seleccionar", True, VERDE)
        superficie.blit(instrucciones, (WIDTH // 2 - instrucciones.get_width() // 2, HEIGHT - 80))
        
        info = FONT_MUY_PEQUENA.render("Sistema de Elementos | Power-ups | Combos | Logros", True, VERDE)
        superficie.blit(info, (WIDTH // 2 - info.get_width() // 2, HEIGHT - 50))

# ============================================================
# pantallas/pantalla_generica.py
"""
Pantalla genérica para instrucciones y créditos
"""
import pygame
from config import *
from estados import ESTADO_OPCIONES

class PantallaGenerica:
    def __init__(self, titulo):
        self.titulo = titulo
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return ESTADO_OPCIONES
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = evento.pos
                boton_atras = pygame.Rect(20, 20, 80, 50)
                if boton_atras.collidepoint(x, y):
                    return ESTADO_OPCIONES
        
        return self.titulo.lower()
    
    def dibujar(self, superficie):
        superficie.fill(BLANCO)
        
        boton_atras = pygame.Rect(20, 20, 80, 50)
        pygame.draw.rect(superficie, CYAN, boton_atras)
        texto_atras = FONT_PEQUENA.render("<-", True, BLANCO)
        superficie.blit(texto_atras, (45, 30))
        
        titulo = FONT_TITULO_MEDIANA.render(self.titulo, True, NEGRO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))

# ============================================================
# main.py
"""
Archivo principal del juego Maho no tsue: Minarai no boken
EJECUTA ESTE ARCHIVO PARA INICIAR EL JUEGO
"""
import pygame
import sys
from config import WIDTH, HEIGHT
from estados import *

# Importar todas las pantallas
from pantallas.inicio import PantallaInicio
from pantallas.menu_principal import MenuPrincipal
from pantallas.menu_opciones import MenuOpciones
from pantallas.menu_ajustes import MenuAjustes
from pantallas.menu_dificultad import MenuSeleccionDificultad
from pantallas.pantalla_generica import PantallaGenerica

# Importar el juego principal
from juego.juego_principal import JuegoMagia

def main():
    # Configuración inicial
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Maho no tsue: Minarai no boken")
    reloj = pygame.time.Clock()
    
    estado_actual = ESTADO_INICIO
    
    # Inicializar todas las pantallas
    pantalla_inicio = PantallaInicio()
    menu_principal = MenuPrincipal()
    menu_opciones = MenuOpciones()
    menu_ajustes = MenuAjustes()
    menu_dificultad = MenuSeleccionDificultad()
    pantalla_instrucciones = PantallaGenerica("Instrucciones")
    pantalla_creditos = PantallaGenerica("Creditos")
    
    # Variable para el juego principal
    juego_principal = None
    
    # Loop principal del juego
    while True:
        eventos = pygame.event.get()
        for evento in eventos:
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        # Actualizar y dibujar según el estado actual
        if estado_actual == ESTADO_INICIO:
            nuevo_estado = pantalla_inicio.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            pantalla_inicio.dibujar(screen)
            
        elif estado_actual == ESTADO_MENU_PRINCIPAL:
            nuevo_estado = menu_principal.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            menu_principal.dibujar(screen)
            
        elif estado_actual == ESTADO_OPCIONES:
            nuevo_estado = menu_opciones.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            menu_opciones.dibujar(screen)
            
        elif estado_actual == ESTADO_AJUSTES:
            nuevo_estado = menu_ajustes.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            menu_ajustes.dibujar(screen)
            
        elif estado_actual == ESTADO_INSTRUCCIONES:
            nuevo_estado = pantalla_instrucciones.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            pantalla_instrucciones.dibujar(screen)
            
        elif estado_actual == ESTADO_CREDITOS:
            nuevo_estado = pantalla_creditos.actualizar(eventos)
            if nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            pantalla_creditos.dibujar(screen)
            
        elif estado_actual == ESTADO_SELECCION_DIFICULTAD:
            nuevo_estado = menu_dificultad.actualizar(eventos)
            if nuevo_estado == ESTADO_JUGANDO:
                # Iniciar el juego con la dificultad elegida
                dificultad = menu_dificultad.dificultad_elegida
                juego_principal = JuegoMagia(dificultad)
                estado_actual = nuevo_estado
            elif nuevo_estado != estado_actual:
                estado_actual = nuevo_estado
            menu_dificultad.dibujar(screen)
            
        elif estado_actual == ESTADO_JUGANDO:
            if juego_principal is not None:
                juego_principal.actualizar(eventos)
                juego_principal.dibujar(screen)
                
                # Verificar si se presiona ESC para volver al menú
                for evento in eventos:
                    if evento.type == pygame.KEYDOWN:
                        if evento.key == pygame.K_ESCAPE and juego_principal.estado == "game_over":
                            estado_actual = ESTADO_MENU_PRINCIPAL
                            juego_principal = None
        
        pygame.display.flip()
        reloj.tick(60)

if __name__ == "__main__":
    main()

# ============================================================
# INSTRUCCIONES PARA CREAR LA ESTRUCTURA DE ARCHIVOS:
# ============================================================
"""
Crea la siguiente estructura de carpetas y archivos:

maho_no_tsue/
│
├── config.py              (Copiar desde arriba hasta "# ===== estados.py")
├── estados.py             (Copiar la sección de estados.py)
├── main.py                (Copiar la sección final de main.py - ESTE ES EL ARCHIVO PRINCIPAL)
│
├── pantallas/
│   ├── __init__.py        (archivo vacío)
│   ├── inicio.py          (Copiar la sección pantallas/inicio.py)
│   ├── menu_principal.py  (Copiar la sección pantallas/menu_principal.py)
│   ├── menu_opciones.py   (Copiar la sección pantallas/menu_opciones.py)
│   ├── menu_ajustes.py    (Copiar la sección pantallas/menu_ajustes.py)
│   ├── menu_dificultad.py (Copiar la sección pantallas/menu_dificultad.py)
│   └── pantalla_generica.py (Copiar la sección pantallas/pantalla_generica.py)
│
└── juego/
    ├── __init__.py            (archivo vacío)
    ├── constantes_juego.py    (Copiar la sección juego/constantes_juego.py)
    ├── sistemas.py            (Copiar la sección juego/sistemas.py)
    ├── entidades.py           (Copiar la sección juego/entidades.py)
    └── juego_principal.py     (Copiar la sección juego/juego_principal.py)

Para ejecutar el juego:
    python main.py

CARACTERÍSTICAS IMPLEMENTADAS:
✓ Sistema de menús completo con navegación
✓ Pantalla de inicio con transición automática
✓ Menú principal con Nueva Partida y Opciones
✓ Menú de opciones con Ajustes, Instrucciones y Créditos
✓ Selección de dificultad (Fácil, Normal, Difícil)
✓ Juego completo con sistema de combate RPG
✓ Sistema de elementos con debilidades y resistencias
✓ Sistema de combos con multiplicadores
✓ Sistema de power-ups (Doble Daño, Regeneración, Mana Infinito, Crítico)
✓ Sistema de logros
✓ Partículas avanzadas con efectos visuales
✓ Integración completa entre menús y juego
✓ Sin caracteres japoneses (solo español)
✓ Código modular y fácil de mantener
"""
