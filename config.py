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

# --- COLORES GLOBALES ---
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS = (100, 100, 100)
GRIS_CLARO = (240, 240, 240)
DORADO = (255, 215, 0)
CYAN = (91, 192, 222)
PURPURA = (180, 70, 200)

# Colores para Menús
ROJO_MENU = (220, 50, 50)
AZUL_CLARO = (100, 200, 255)
VERDE = (76, 175, 80)
VERDE_OSCURO = (56, 142, 60)

# Colores para el Juego (Nuevos colores para las barras y efectos)
ROJO = (255, 50, 50)           # Rojo de daño/enemigo
ROJO_OSCURO = (150, 0, 0)      # Fondo de la barra de vida
NARANJA = (255, 150, 50)       # Daño Super Efectivo / Fuego
NARANJA_COMBO = (255, 100, 0)  # Color de Combo
AMARILLO = (255, 215, 0)       # Experiencia / Puntos
AZUL = (50, 150, 255)          # Color de Glacius
AZUL_MANA = (0, 100, 200)      # Barra de Maná
VERDE_JUEGO = (76, 175, 80)    # Color de Éxito / Vida
VERDE_VIDA = (50, 200, 50)     # Barra de Vida
CELESTE = (100, 200, 255)      # Color de Hielo

# --- CONFIGURACIÓN DE FUENTES ---
# Fuentes para el menú
FONT_TITULO_GRANDE = pygame.font.Font(None, 80)
FONT_TITULO_MEDIANA = pygame.font.Font(None,  50)
FONT_MUY_PEQUENA = pygame.font.Font(None, 20)
# Fuentes generales
FONT_GRANDE = pygame.font.Font(None, 60)
FONT_MEDIANA = pygame.font.Font(None, 48)
FONT_PEQUENA = pygame.font.Font(None, 30)

# Fuentes específicas para la interfaz del juego
FONT_GRANDE_JUEGO = pygame.font.Font(None, 45)
FONT_MEDIANA_JUEGO = pygame.font.Font(None, 30)
FONT_PEQUENA_JUEGO = pygame.font.Font(None, 24)
FONT_MINI = pygame.font.Font(None, 18)

# --- OTROS PARÁMETROS ---
FPS = 60
TITULO_JUEGO = "Maho no tsue: Minarai no boken"