# ============================================================
# pantallas/inicio.py
"""
Pantalla inicial que muestra el título y espera una pulsación.
"""
import pygame
from pantallas.pantalla_generica import PantallaGenerica
from config import * # Importa todas las fuentes y colores
import time

class PantallaInicio(PantallaGenerica):
    def __init__(self):
        # Inicializa la clase padre con un título, aunque no lo usemos visualmente aquí
        super().__init__(titulo="INICIO") 
        self.tiempo_inicio = time.time()
        self.duracion_minima = 5.0  # Mínimo de 2 segundos en pantalla

    def actualizar(self, eventos):
        """
        Gestiona eventos de entrada para pasar al menú principal.
        """
        tiempo_actual = time.time()
        
        # Solo permite pasar después de la duración mínima
        if tiempo_actual - self.tiempo_inicio < self.duracion_minima:
            return "INICIO"

        # --- Lógica de Detección de Entrada (La clave del problema) ---
        for evento in eventos:
            if evento.type == pygame.KEYDOWN or evento.type == pygame.MOUSEBUTTONDOWN:
                # Cualquier pulsación de tecla o clic del ratón pasa al menú principal
                return "MENU_PRINCIPAL" 
                
        return "INICIO"

    def dibujar(self, superficie):
        self.dibujar_fondo_generico(superficie)
        
        # Título principal
        titulo = FONT_TITULO_GRANDE.render("Maho no tsue", True, ROJO_MENU)
        rect_titulo = titulo.get_rect(center=(WIDTH // 2, HEIGHT // 3))
        superficie.blit(titulo, rect_titulo)
        
        # Subtítulo
        subtitulo = FONT_TITULO_MEDIANA.render("Minarai no boken", True, ROJO_MENU)
        rect_subtitulo = subtitulo.get_rect(center=(WIDTH // 2, HEIGHT // 3 + 80))
        superficie.blit(subtitulo, rect_subtitulo)
        
        # Mensaje de acción con efecto de parpadeo (blink)
        tiempo = time.time()
        # El mensaje parpadea cada 0.8 segundos
        if int(tiempo * 1.5) % 2 == 0:
            mensaje = FONT_PEQUENA.render("Presiona cualquier tecla o haz click...", True, DORADO)
            rect_mensaje = mensaje.get_rect(center=(WIDTH // 2, HEIGHT - 150))
            superficie.blit(mensaje, rect_mensaje)