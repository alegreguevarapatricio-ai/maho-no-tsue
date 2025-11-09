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