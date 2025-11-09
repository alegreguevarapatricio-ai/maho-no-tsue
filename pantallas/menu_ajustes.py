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