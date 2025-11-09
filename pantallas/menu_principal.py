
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