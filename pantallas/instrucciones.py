# ============================================================
# pantallas/instrucciones.py
"""
Pantalla que muestra las instrucciones de juego.
"""
import pygame
from pantallas.pantalla_generica import PantallaGenerica
from config import *

class PantallaInstrucciones(PantallaGenerica):
    def __init__(self):
        super().__init__(titulo="INSTRUCCIONES")
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                # Al presionar cualquier tecla o Enter, vuelve al menú de opciones
                if evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE:
                    return "MENU_OPCIONES"
        return "INSTRUCCIONES"

    def dibujar(self, superficie):
        self.dibujar_fondo_generico(superficie)
        
        # Título
        titulo = FONT_TITULO_GRANDE.render("INSTRUCCIONES DE JUEGO", True, DORADO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 80))

        # Texto de Instrucciones
        instrucciones = [
            "OBJETIVO: Derrota enemigos lanzando hechizos.",
            "COMBATE: Escribe el nombre del hechizo (ej. IGNIS) y presiona ENTER.",
            "VELOCIDAD: Cuanto más rápido escribas, mayor es tu bonificación de puntos.",
            "ELEMENTOS:",
            "  - Fuego: Bueno contra Hielo.",
            "  - Hielo: Bueno contra Fuego.",
            "  - Viento: Bueno contra Tierra.",
            "  - Tierra: Bueno contra Viento.",
            "REQUISITOS: Cada hechizo cuesta MANA.",
            "GESTIÓN: Mantén tu combo de aciertos para ganar más puntos.",
            "RETORNO: Presiona ESC o ENTER para volver al menú.",
        ]
        
        y = 200
        for linea in instrucciones:
            # Usamos FONT_PEQUENA para el cuerpo del texto
            texto_linea = FONT_PEQUENA.render(linea, True, BLANCO)
            superficie.blit(texto_linea, (WIDTH // 2 - texto_linea.get_width() // 2, y))
            y += FONT_PEQUENA.get_height() + 10