"""
Clases Jugador y Enemigo
"""
import pygame # <--- ASEGÚRATE DE QUE ESTE IMPORT ESTÉ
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
        
        # --- IMAGEN Y RECT ---
        self.image = None 
        self.rect = pygame.Rect(0, 0, 250, 250) 
        
        # --- LÓGICA DE PARPADEO ---
        self.hit_effect_active = False
        self.hit_effect_duration = 150 # Duración del parpadeo en milisegundos
        self.hit_effect_timer = 0
    
    def recibir_dano(self, dano, elemento_ataque):
        multiplicador = 1.0
        
        if elemento_ataque in DEBILIDADES.get(self.elemento, []):
            multiplicador = 2.0
        elif elemento_ataque in RESISTENCIAS.get(self.elemento, []):
            multiplicador = 0.5
        
        dano_final = int(dano * multiplicador)
        self.vida_actual = max(0, self.vida_actual - dano_final)
        
        # --- Activar el efecto de parpadeo ---
        self.hit_effect_active = True
        self.hit_effect_timer = pygame.time.get_ticks() 
        
        return self.vida_actual > 0, multiplicador, dano_final
    
    # --- ESTE ES EL MÉTODO QUE FALTABA ---
    def actualizar(self):
        """ Actualiza el estado del enemigo (ej. el efecto de parpadeo) """
        if self.hit_effect_active:
            tiempo_actual = pygame.time.get_ticks()
            if tiempo_actual - self.hit_effect_timer > self.hit_effect_duration:
                self.hit_effect_active = False

    def atacar(self):
        return self.ataque_base + random.randint(-5, 5)