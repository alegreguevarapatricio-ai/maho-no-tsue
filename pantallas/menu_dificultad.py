# ============================================================
# pantallas/menu_dificultad.py
"""
Pantalla que permite al jugador seleccionar la dificultad del juego.
"""
import pygame
from pantallas.pantalla_generica import PantallaGenerica
from config import * # Asegúrate de que este archivo exista y contenga el diccionario DIFICULTADES
from juego.constantes_juego import DIFICULTADES 

class MenuDificultad(PantallaGenerica):
    def __init__(self):
        super().__init__(titulo="MENU DIFICULTAD")
        # Usamos las claves del diccionario DIFICULTADES y añadimos 'VOLVER'
        self.opciones = list(DIFICULTADES.keys()) + ["VOLVER"]
        self.indice_seleccionado = 0
    
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.indice_seleccionado = (self.indice_seleccionado - 1) % len(self.opciones)
                elif evento.key == pygame.K_DOWN:
                    self.indice_seleccionado = (self.indice_seleccionado + 1) % len(self.opciones)
                elif evento.key == pygame.K_RETURN:
                    opcion = self.opciones[self.indice_seleccionado]
                    
                    if opcion in DIFICULTADES:
                        return opcion # Retorna la dificultad seleccionada para iniciar el juego
                    elif opcion == "VOLVER":
                        return "MENU_PRINCIPAL" # Retorna al menú principal
                        
        return "MENU_DIFICULTAD" # Permanece en esta pantalla

    def dibujar(self, superficie):
        self.dibujar_fondo_generico(superficie)
        
        # Título
        titulo = FONT_TITULO_MEDIANA.render("SELECCIONA DIFICULTAD", True, DORADO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 100))

        y = 250
        for i, opcion in enumerate(self.opciones):
            color = ROJO_MENU if i == self.indice_seleccionado else BLANCO
            
            # Descripción de la dificultad (si no es "VOLVER")
            desc = ""
            if opcion in DIFICULTADES:
                desc = f" ({DIFICULTADES[opcion]['multiplicador_puntos']}x Pts | {DIFICULTADES[opcion]['tiempo_base_hechizo']}s)"
                
            texto_opcion = FONT_MEDIANA.render(f"{opcion}{desc}", True, color)
            superficie.blit(texto_opcion, (WIDTH // 2 - texto_opcion.get_width() // 2, y))
            
            # Dibujar el cursor
            if i == self.indice_seleccionado:
                pygame.draw.circle(superficie, ROJO_MENU, (WIDTH // 2 - texto_opcion.get_width() // 2 - 20, y + FONT_MEDIANA.get_height() // 2), 5)

            y += 60
            
            if opcion in DIFICULTADES:
                 # Dibujar una línea de explicación debajo del título si está seleccionado
                if i == self.indice_seleccionado:
                    explicacion = DIFICULTADES[opcion]["descripcion"]
                    texto_explicacion = FONT_PEQUENA.render(explicacion, True, GRIS_CLARO)
                    superficie.blit(texto_explicacion, (WIDTH // 2 - texto_explicacion.get_width() // 2, HEIGHT - 100))