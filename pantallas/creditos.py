# ============================================================
# pantallas/creditos.py
"""
Pantalla que muestra los créditos del juego.
"""
import pygame
from pantallas.pantalla_generica import PantallaGenerica
from config import * # <-- La importación termina aquí

# La definición de la clase debe ir en una nueva línea
class PantallaCreditos(PantallaGenerica): 
    def __init__(self):
        super().__init__(titulo="CRÉDITOS")
        # Lista de créditos
        self.creditos = [
            "JUEGO: Maho no tsue: Minarai no boken",
            " ",
            "IDEA Y CONCEPTO:",
            "  Tu Nombre/Alias",
            " ",
            "ASISTENCIA EN CODIFICACIÓN:",
            "  Gemini (Google)",
            " ",
            "DESARROLLADO USANDO:",
            "  Python & Pygame",
            " ",
            "AGRADECIMIENTOS ESPECIALES:",
            "  A todos los que juegan y aprenden.",
            " ",
            "VERSIÓN: 0.9",
        ]
        
    def actualizar(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                # Al presionar cualquier tecla o Enter, vuelve al menú de opciones
                if evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE:
                    return "MENU_OPCIONES"
        return "CREDITOS"

    def dibujar(self, superficie):
        self.dibujar_fondo_generico(superficie)
        
        # Título
        titulo = FONT_TITULO_MEDIANA.render("CRÉDITOS", True, DORADO)
        superficie.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 80))

        # Texto de Créditos
        y = 180
        for linea in self.creditos:
            # Usamos FONT_PEQUENA para el cuerpo del texto
            color = DORADO if ":" in linea else BLANCO
            if linea == " ": # Saltos de línea
                y += 20
                continue

            texto_linea = FONT_PEQUENA.render(linea, True, color)
            superficie.blit(texto_linea, (WIDTH // 2 - texto_linea.get_width() // 2, y))
            y += FONT_PEQUENA.get_height() + 5
            
        # Mensaje de retorno
        mensaje_retorno = FONT_MINI.render("Presiona ENTER o ESC para volver", True, GRIS_CLARO)
        superficie.blit(mensaje_retorno, (WIDTH // 2 - mensaje_retorno.get_width() // 2, HEIGHT - 50))