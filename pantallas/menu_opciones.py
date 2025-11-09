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
        
        titulo = FONT_MUY_PEQUENA.render("Opciones", True, NEGRO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))
        
        y_pos = HEIGHT // 2 - 50
        for i, opcion in enumerate(self.opciones):
            opcion_rect = pygame.Rect(WIDTH // 2 - 120, y_pos + i * 90, 240, 70)
            
            color_boton = VERDE_OSCURO if i == self.opcion_seleccionada else VERDE
            pygame.draw.rect(superficie, color_boton, opcion_rect)
            
            texto_opcion = FONT_MEDIANA.render(opcion, True, BLANCO)
            superficie.blit(texto_opcion, (WIDTH // 2 - texto_opcion.get_width() // 2, y_pos + i * 90 + 20))

# ============================================================