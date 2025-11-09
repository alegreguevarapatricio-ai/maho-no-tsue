"""
Clase principal del juego
"""
import pygame
import time
import math
import random
from config import * # Necesitamos FONT_PEQUENA_JUEGO, etc.
from estados import ESTADO_MENU_PRINCIPAL
from juego.constantes_juego import DIFICULTADES, HECHIZOS, DEBILIDADES, RESISTENCIAS
# Importar la nueva clase SistemaTextosFlotantes
from juego.sistemas import SistemaParticulasAvanzado, SistemaLogros, PowerUp, SistemaTextosFlotantes 
from juego.entidades import Jugador, Enemigo

# Definiciones adicionales que pueden faltar en config.py
ROJO_MENU = (220, 50, 50)
AZUL_MANA = (0, 100, 200)
VERDE_VIDA = (50, 200, 50)
NARANJA_COMBO = (255, 100, 0)
ROJO_OSCURO = (150, 0, 0)
NARANJA = (255, 150, 50) # Asegúrate de que NARANJA esté definido

class JuegoMagia:
    def __init__(self, dificultad="NORMAL"):
        self.dificultad = dificultad
        self.config_dificultad = DIFICULTADES[dificultad]
        self.jugador = Jugador()

        try:
            self.background_image = pygame.image.load('assets/background.png').convert()
            self.background_image = pygame.transform.scale(self.background_image, (WIDTH, HEIGHT))
            self.enemy_image_original = pygame.image.load('assets/enemy.png').convert_alpha()
        except pygame.error as e:
            print(f"Error al cargar assets: {e}")
            self.background_image = pygame.Surface((WIDTH, HEIGHT))
            self.background_image.fill(NEGRO)
            self.enemy_image_original = pygame.Surface((200, 200), pygame.SRCALPHA)
            pygame.draw.circle(self.enemy_image_original, (255, 0, 0), (100, 100), 100)

        self.enemigo = None
        self.crear_nuevo_enemigo(1)
        
        # --- MODIFICADO: AÑADIDO SISTEMA DE TEXTOS FLOTANTES ---
        self.sistema_textos_flotantes = SistemaTextosFlotantes()
        # --- FIN MODIFICACIÓN ---

        self.texto_actual = ""
        
        # --- MODIFICADO: NO ELEGIMOS UN HECHIZO OBJETIVO INICIAL ---
        self.hechizo_objetivo = None 
        # --- FIN MODIFICACIÓN ---
        
        self.sistema_particulas = SistemaParticulasAvanzado()
        self.sistema_logros = SistemaLogros()
        
        # --- MODIFICADO: ELIMINAR PROGRESO DE DIBUJO ---
        # self.progreso_dibujo = 0 # <- BORRAR ESTA LÍNEA
        # --- FIN MODIFICACIÓN ---
        
        self.angulo_rotacion = 0
        self.tiempo_inicio = time.time()
        self.estado = "escribiendo"
        self.tiempo_efecto = 0
        self.mensaje_experiencia = ""
        self.tiempo_mensaje = 0
        self.regeneracion_mana = 0
        self.tiempo_hechizo = 0
        self.mensaje_efectividad = ""
        self.color_efectividad = BLANCO
    
    def crear_nuevo_enemigo(self, nivel):
        # ... (este método se mantiene igual)
        self.enemigo = Enemigo(nivel)
        
        escala = 1.0 + (nivel * 0.05)
        ancho = min(int(250 * escala), 400)
        alto = min(int(250 * escala), 400)
        
        self.enemigo.image = pygame.transform.scale(self.enemy_image_original, (ancho, alto))
        self.enemigo.rect = self.enemigo.image.get_rect()
        
        # Centrarlo en el área de dibujo de hechizos, un poco arriba
        self.enemigo.rect.center = (WIDTH // 2, HEIGHT // 2 - 50) 
        
    # --- MODIFICADO: obtener_hechizo_aleatorio ya no se usa ---
    def obtener_hechizo_aleatorio(self):
        return random.choice(self.config_dificultad["hechizos"])

    def lanzar_efectos_hechizo(self, hechizo, x, y, efectividad=1.0):
        # ... (Este método se mantiene igual)
        config = HECHIZOS[hechizo]
        intensidad = 2.0 * efectividad
        
        self.sistema_particulas.crear_efecto_explosion(x, y, config["color_interior"], "magia", intensidad)
        
        if hechizo == "IGNIS":
            self.sistema_particulas.crear_efecto_explosion(x, y, NARANJA, "fuego", 1.5 * efectividad)
            self.sistema_particulas.crear_efecto_aura(x, y, 100, ROJO, int(90 * efectividad))
        elif hechizo == "GLACIUS":
            self.sistema_particulas.crear_efecto_explosion(x, y, CELESTE, "hielo", 1.5 * efectividad)
            self.sistema_particulas.crear_efecto_remolino(x, y, 80, AZUL, int(120 * efectividad))
        elif hechizo == "VENTUS":
            self.sistema_particulas.crear_efecto_remolino(x, y, 120, VERDE_JUEGO, int(100 * efectividad))
        elif hechizo == "TERRA":
            self.sistema_particulas.crear_efecto_aura(x, y, 120, (139, 69, 19), int(150 * efectividad))
        
        if self.jugador.combos.combo_actual >= 5:
            self.sistema_particulas.crear_efecto_explosion(x, y, AMARILLO, "magia", 1.5)
            self.sistema_particulas.crear_efecto_aura(x, y, 150, PURPURA, 60)
    
    def otorgar_powerup_aleatorio(self):
        # ... (Este método se mantiene igual)
        if random.random() < 0.3:
            tipos = ["DOBLE_DANO", "REGENERACION", "MANA_INFINITO", "CRITICO"]
            tipo_elegido = random.choice(tipos)
            self.jugador.agregar_powerup(tipo_elegido)
            return tipo_elegido
        return None
    
    # --- MODIFICADO: DIBUJAR BARRAS DE ESTADO DEL JUGADOR Y ENEMIGO ---
    def dibujar_barras_rpg(self, superficie):
        
        # --- 1. BARRAS DEL JUGADOR (PARTE INFERIOR) ---
        ancho_barra = 400
        alto_barra = 10  # Delgadas
        x_base = WIDTH // 2 - ancho_barra // 2
        y_base = HEIGHT - 80 # Nueva posición: cerca de la parte inferior
        
        # Barra de VIDA
        pygame.draw.rect(superficie, ROJO_OSCURO, (x_base, y_base, ancho_barra, alto_barra))
        vida_ancho = (self.jugador.vida_actual / self.jugador.vida_maxima) * ancho_barra
        pygame.draw.rect(superficie, VERDE_VIDA, (x_base, y_base, vida_ancho, alto_barra))
        pygame.draw.rect(superficie, BLANCO, (x_base, y_base, ancho_barra, alto_barra), 1)
        
        # Barra de MANÁ
        y_mana = y_base + alto_barra + 5
        pygame.draw.rect(superficie, GRIS, (x_base, y_mana, ancho_barra, alto_barra))
        mana_ancho = (self.jugador.mana_actual / self.jugador.mana_maximo) * ancho_barra
        pygame.draw.rect(superficie, AZUL_MANA, (x_base, y_mana, mana_ancho, alto_barra))
        pygame.draw.rect(superficie, BLANCO, (x_base, y_mana, ancho_barra, alto_barra), 1)

        # Barra de EXPERIENCIA (NUEVA)
        y_exp = y_mana + alto_barra + 5
        pygame.draw.rect(superficie, (50, 50, 50), (x_base, y_exp, ancho_barra, 8)) # 8px de alto, más delgada
        exp_ancho = (self.jugador.experiencia / self.jugador.experiencia_siguiente_nivel) * ancho_barra
        pygame.draw.rect(superficie, AMARILLO, (x_base, y_exp, exp_ancho, 8))
        pygame.draw.rect(superficie, BLANCO, (x_base, y_exp, ancho_barra, 8), 1)
        
        # Info: Puntos (Izquierda)
        texto_puntos = FONT_PEQUENA_JUEGO.render(f"Pts: {self.jugador.puntos}", True, AMARILLO)
        superficie.blit(texto_puntos, (x_base - texto_puntos.get_width() - 10, y_exp - 5))
        
        # Info: Nivel (Derecha)
        texto_nivel = FONT_PEQUENA_JUEGO.render(f"Nv.{self.jugador.nivel}", True, BLANCO)
        superficie.blit(texto_nivel, (x_base + ancho_barra + 10, y_exp - 5))
        
        # --- 2. BARRA DEL ENEMIGO (A SUS PIES) ---
        if self.enemigo:
            # Posición en pantalla del enemigo (rect.center es la mitad, rect.bottom es la parte inferior)
            x_enemigo = self.enemigo.rect.centerx
            y_enemigo = self.enemigo.rect.bottom + 10 # 10px debajo del enemigo
            
            ancho_enemigo = 150 # Barra pequeña
            alto_enemigo = 8
            
            x_barra = x_enemigo - ancho_enemigo // 2
            
            # Barra de Vida del Enemigo
            pygame.draw.rect(superficie, ROJO_OSCURO, (x_barra, y_enemigo, ancho_enemigo, alto_enemigo))
            vida_enemigo_ancho = (self.enemigo.vida_actual / self.enemigo.vida_maxima) * ancho_enemigo
            pygame.draw.rect(superficie, ROJO, (x_barra, y_enemigo, vida_enemigo_ancho, alto_enemigo))
            pygame.draw.rect(superficie, BLANCO, (x_barra, y_enemigo, ancho_enemigo, alto_enemigo), 1)
            
            # Texto: Nivel y Elemento
            texto_nivel_enemigo = FONT_MINI.render(f"Nv.{self.enemigo.nivel} | {self.enemigo.elemento}", True, self.enemigo.color)
            superficie.blit(texto_nivel_enemigo, (x_enemigo - texto_nivel_enemigo.get_width() // 2, y_enemigo - 18))
            
            # Texto: Vida actual/máxima
            texto_vida_enemigo = FONT_MINI.render(f"{self.enemigo.vida_actual}/{self.enemigo.vida_maxima}", True, BLANCO)
            superficie.blit(texto_vida_enemigo, (x_enemigo - texto_vida_enemigo.get_width() // 2, y_enemigo + alto_enemigo + 2))
    # --- FIN MODIFICACIÓN DIBUJAR BARRAS ---

    def dibujar_powerups_activos(self, superficie):
        # ... (Este método se mantiene igual, pero lo movemos a la derecha)
        if not self.jugador.powerups:
            return
        
        x_inicio = WIDTH - 250 # Nueva posición: Derecha
        y_inicio = 20
        
        for i, powerup in enumerate(self.jugador.powerups):
            if powerup.activo:
                y = y_inicio + (i * 60)
                
                pygame.draw.rect(superficie, (50, 50, 50, 180), (x_inicio, y, 200, 50), border_radius=8)
                pygame.draw.rect(superficie, powerup.color, (x_inicio, y, 200, 50), 2, border_radius=8)
                
                texto_icono = FONT_MEDIANA_JUEGO.render(powerup.icono, True, powerup.color)
                superficie.blit(texto_icono, (x_inicio + 10, y + 8))
                
                texto_nombre = FONT_MINI.render(powerup.nombre, True, BLANCO)
                superficie.blit(texto_nombre, (x_inicio + 50, y + 10))
                
                tiempo_restante = powerup.tiempo_restante()
                progreso = tiempo_restante / powerup.duracion # Usar la duración real
                
                barra_ancho = 140
                pygame.draw.rect(superficie, GRIS, (x_inicio + 50, y + 30, barra_ancho, 8))
                pygame.draw.rect(superficie, powerup.color, (x_inicio + 50, y + 30, int(barra_ancho * progreso), 8))

    # --- MODIFICADO: ELIMINAR ESTE MÉTODO (YA NO SE USA) ---
    def dibujar_barra_progreso_hechizo(self, superficie):
        pass # ELIMINADO

    def dibujar_info_combo(self, superficie):
        # ... (Este método se mantiene igual, pero lo movemos a la izquierda)
        if self.jugador.combos.combo_actual > 0:
            x = 20 # Nueva posición: Izquierda
            y = 20
            
            pygame.draw.rect(superficie, (50, 50, 50, 180), (x, y, 180, 80), border_radius=10)
            texto_combo = FONT_MEDIANA_JUEGO.render(f"COMBO x{self.jugador.combos.combo_actual}", True, NARANJA_COMBO)
            superficie.blit(texto_combo, (x + 20, y + 15))
            
            texto_multiplicador = FONT_PEQUENA_JUEGO.render(f"Multi: {self.jugador.combos.multiplicador_combo}x", True, AMARILLO)
            superficie.blit(texto_multiplicador, (x + 20, y + 45))
            
            tiempo_restante = self.jugador.combos.tiempo_restante_combo(time.time())
            progreso_tiempo = tiempo_restante / self.jugador.combos.ventana_combo
            
            pygame.draw.rect(superficie, GRIS, (x + 20, y + 65, 140, 8))
            if progreso_tiempo > 0:
                pygame.draw.rect(superficie, VERDE_JUEGO, (x + 20, y + 65, int(140 * progreso_tiempo), 8))
    
    def dibujar_info_dificultad(self, superficie):
        # ... (Este método se mantiene igual, lo movemos cerca del combo)
        texto_dificultad = FONT_PEQUENA_JUEGO.render(f"Dificultad: {self.dificultad}", True, BLANCO)
        superficie.blit(texto_dificultad, (20, 110))
        texto_multiplicador = FONT_PEQUENA_JUEGO.render(f"Multi: {self.config_dificultad['multiplicador_puntos']}x", True, AMARILLO)
        superficie.blit(texto_multiplicador, (20, 135))

    # --- MODIFICADO: ELIMINAR LÓGICA DE CÍRCULO PROGRESIVO ---
    def dibujar_circulo_progresivo(self, superficie, hechizo, progreso):
        # Mantenemos el código de dibujo de hechizos pero sin la progresión visual forzada
        if not hechizo:
            return WIDTH // 2, HEIGHT // 2 # Si no hay hechizo, devuelve el centro
            
        config = HECHIZOS[hechizo]
        centro_x, centro_y = self.enemigo.rect.centerx, self.enemigo.rect.centery - 50 # Dibujar encima del enemigo
        
        # Dibujar Círculo Exterior (completo, ya no es progresivo)
        radio = config["radio"]
        pygame.draw.circle(superficie, config["color_exterior"], (centro_x, centro_y), radio, 4)
        
        # Dibujar Círculo Interior (completo)
        radio_interior = config["radio"] * 0.6
        pygame.draw.circle(superficie, config["color_interior"], (centro_x, centro_y), int(radio_interior), 2)
        
        # Dibujar Símbolo
        simbolo_text = self.obtener_simbolo(hechizo)
        texto = FONT_GRANDE.render(simbolo_text, True, config["color_interior"])
        rect = texto.get_rect(center=(centro_x, centro_y))
        superficie.blit(texto, rect)

        return centro_x, centro_y
    # --- FIN MODIFICACIÓN DIBUJAR CÍRCULO ---
    
    def obtener_simbolo(self, hechizo):
        # ... (Este método se mantiene igual)
        simbolos = {
            "IGNIS": "*", "GLACIUS": "+", "VENTUS": "~", "TERRA": "#",
            "LUMOS": "o", "UMBRA": "@", "AQUA": "=", "AER": "-"
        }
        return simbolos.get(hechizo, "*")
    
    def actualizar(self, eventos):
        self.jugador.actualizar_powerups()
        
        if self.enemigo:
            self.enemigo.actualizar()
        
        # --- AÑADIDO: Actualizar textos flotantes ---
        self.sistema_textos_flotantes.actualizar()
        # --- FIN AÑADIDO ---
        
        # Regenerar mana
        self.regeneracion_mana += 1
        if self.regeneracion_mana >= 60:
            self.jugador.regenerar_mana(2)
            self.regeneracion_mana = 0
        
        # Power-up de regeneración
        for powerup in self.jugador.powerups:
            if powerup.tipo == "REGENERACION" and powerup.activo:
                if self.regeneracion_mana % 30 == 0:
                    self.jugador.curar(1)
        
        # Verificar si se perdió el combo
        if self.jugador.combos.combo_actual > 0:
            if self.jugador.combos.tiempo_restante_combo(time.time()) <= 0:
                self.jugador.combos.reiniciar_combo()
        
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if self.estado == "escribiendo":
                    # --- MODIFICADO: ELIMINAR LÓGICA DE HECHIZO OBJETIVO FORZADO ---
                    if evento.key == pygame.K_RETURN:
                        
                        # 1. Chequeo: Verificamos si el texto escrito es un hechizo válido
                        hechizo_ingresado = self.texto_actual.upper()
                        if hechizo_ingresado not in HECHIZOS:
                            self.estado = "error"
                            self.tiempo_efecto = time.time()
                            self.jugador.combos.reiniciar_combo()
                            self.texto_actual = ""
                            continue # Salir del evento
                            
                        self.hechizo_objetivo = hechizo_ingresado # Establecer el hechizo objetivo para el dibujo
                        config = HECHIZOS[self.hechizo_objetivo]
                        
                        tiempo_fin = time.time()
                        velocidad = max(0.1, 10 / (tiempo_fin - self.tiempo_inicio))
                        
                        # 2. El hechizo es válido, continuar con el combate
                        if self.jugador.usar_mana(config["costo_mana"]):
                            combo = self.jugador.combos.registrar_acierto(time.time())
                            # ... (resto de lógica de combo, puntos, etc. se mantiene igual)

                            puntos_base = 100
                            puntos_ganados = self.jugador.agregar_puntos(
                                puntos_base, 
                                velocidad, 
                                self.config_dificultad["bonus_velocidad"]
                            )
                            
                            # ... (resto de lógica de logros)
                            
                            dano = config["dano"]
                            
                            # ... (resto de lógica de power-ups, daño, etc. se mantiene igual)
                            
                            dano = int(dano * self.jugador.combos.multiplicador_combo)
                            
                            elemento_ataque = config["elemento"]
                            enemigo_vive, efectividad, dano_final = self.enemigo.recibir_dano(dano, elemento_ataque)
                            
                            # ... (lógica de mensajes de efectividad)
                            if efectividad > 1.0:
                                self.mensaje_efectividad = "SUPER EFECTIVO!"
                                self.color_efectividad = VERDE_JUEGO
                                self.sistema_logros.verificar_logro("SUPER_EFECTIVO")
                            elif efectividad < 1.0:
                                self.mensaje_efectividad = "No muy efectivo..."
                                self.color_efectividad = GRIS
                            else:
                                self.mensaje_efectividad = ""

                            centro_x, centro_y = self.enemigo.rect.center 
                            
                            # 1. Mostrar daño al enemigo (Texto Flotante)
                            color_dano = ROJO if efectividad <= 1.0 else NARANJA
                            self.sistema_textos_flotantes.agregar_texto(f"-{dano_final}", color_dano, centro_x, centro_y - 50, size=40)
                            
                            # 2. Mostrar puntos ganados (Texto Flotante)
                            self.sistema_textos_flotantes.agregar_texto(f"+{puntos_ganados}", AMARILLO, centro_x - 100, centro_y + 100, size=25)
                            
                            self.lanzar_efectos_hechizo(self.hechizo_objetivo, centro_x, centro_y, efectividad)
                            
                            self.estado = "exito"
                            self.tiempo_efecto = time.time()
                            
                            if not enemigo_vive:
                                # ... (lógica de derrota de enemigo y nivel up)
                                self.jugador.enemigos_derrotados += 1
                                # ... (lógica de logros)
                                exp_ganada = self.enemigo.nivel * 25
                                nivel_up = self.jugador.ganar_experiencia(exp_ganada)
                                # ... (lógica de mensaje y powerup)
                                
                                self.mensaje_experiencia = f"Enemigo derrotado! +{exp_ganada} EXP | +{puntos_ganados} pts"
                                if nivel_up:
                                    self.mensaje_experiencia += f" | {nivel_up}"
                                powerup_obtenido = self.otorgar_powerup_aleatorio()
                                if powerup_obtenido:
                                    powerup_obj = [p for p in self.jugador.powerups if p.tipo == powerup_obtenido][-1]
                                    self.mensaje_experiencia += f" | {powerup_obj.nombre}!"
                                self.tiempo_mensaje = time.time()
                                
                                self.crear_nuevo_enemigo(self.enemigo.nivel + 1)
                            else:
                                dano_enemigo = self.enemigo.atacar()
                                if not self.jugador.recibir_dano(dano_enemigo):
                                    self.estado = "game_over"
                                else:
                                    # 3. Mostrar daño recibido (Texto Flotante)
                                    self.sistema_textos_flotantes.agregar_texto(f"-{dano_enemigo}", ROJO_MENU, 150, 50, size=30)
                                    self.mensaje_experiencia = f"{dano_final} de dano! ({efectividad}x) | Recibes {dano_enemigo}"
                                    if combo >= 3:
                                        self.mensaje_experiencia += f" | Combo x{combo}!"
                                    self.tiempo_mensaje = time.time()
                            
                            self.jugador.ganar_experiencia(10)
                        else:
                            self.estado = "sin_mana"
                            self.tiempo_efecto = time.time()
                            self.hechizo_objetivo = hechizo_ingresado # Mantener el hechizo para el dibujo
                        self.texto_actual = ""
                    # --- FIN MODIFICACIÓN DE RETURN ---
                    
                    elif evento.key == pygame.K_BACKSPACE:
                        self.texto_actual = self.texto_actual[:-1]
                    else:
                        if len(self.texto_actual) < 20:
                            self.texto_actual += evento.unicode
                            if len(self.texto_actual) == 1:
                                self.tiempo_inicio = time.time()
                    
                    # --- MODIFICADO: ELIMINAR CÁLCULO DE PROGRESO DE DIBUJO ---
                    # self.progreso_dibujo = min(len(self.texto_actual) / len(self.hechizo_objetivo), 1.0) # <- BORRADO
                    # --- FIN MODIFICACIÓN ---

        self.sistema_particulas.actualizar()
        self.angulo_rotacion += 0.02
        
        if self.estado in ["exito", "error", "sin_mana"]:
            if time.time() - self.tiempo_efecto > 2:
                self.estado = "escribiendo"
                self.hechizo_objetivo = None # Ya no tenemos un objetivo forzado
                self.tiempo_inicio = time.time()
                self.mensaje_efectividad = ""
    
    def dibujar(self, superficie):
        superficie.blit(self.background_image, (0, 0))
        
        if self.enemigo and self.enemigo.image:
            if self.enemigo.hit_effect_active:
                tinted_image = self.enemigo.image.copy()
                tinted_image.fill((255, 150, 150), special_flags=pygame.BLEND_RGBA_MULT)
                superficie.blit(tinted_image, self.enemigo.rect)
            else:
                superficie.blit(self.enemigo.image, self.enemigo.rect)

        self.sistema_particulas.dibujar(superficie)
        
        # Dibujar el círculo si el jugador ha comenzado a escribir un hechizo (self.hechizo_objetivo != None)
        if self.hechizo_objetivo:
            self.dibujar_circulo_progresivo(superficie, self.hechizo_objetivo, 1.0) # Siempre dibuja completo

        # --- AÑADIDO: Dibujar textos flotantes ---
        self.sistema_textos_flotantes.dibujar(superficie)
        # --- FIN AÑADIDO ---
        
        self.dibujar_barras_rpg(superficie)
        self.dibujar_info_combo(superficie)
        self.dibujar_info_dificultad(superficie)
        self.dibujar_powerups_activos(superficie)
        
        self.sistema_logros.dibujar_notificacion(superficie)
        
        # --- MODIFICADO: Instrucciones en el centro inferior ---
        texto_instruccion = FONT_MEDIANA_JUEGO.render("Escribe tu Hechizo (IGNIS, GLACIUS, etc.)", True, BLANCO)
        superficie.blit(texto_instruccion, (WIDTH // 2 - texto_instruccion.get_width() // 2, HEIGHT - 160))
        
        # Mostrar el texto de entrada actual
        texto_entrada = FONT_GRANDE.render(self.texto_actual, True, BLANCO)
        superficie.blit(texto_entrada, (WIDTH // 2 - texto_entrada.get_width() // 2, HEIGHT - 120))
        
        # --- Informacion del hechizo si se está escribiendo uno válido ---
        if self.hechizo_objetivo and self.hechizo_objetivo in HECHIZOS:
            config = HECHIZOS[self.hechizo_objetivo]
            texto_costo = FONT_PEQUENA_JUEGO.render(f"Costo: {config['costo_mana']} mana | Dano: {config['dano']} | Elemento: {config['elemento']}", True, BLANCO)
            superficie.blit(texto_costo, (WIDTH // 2 - texto_costo.get_width() // 2, HEIGHT - 100))
        # --- FIN MODIFICACIÓN ---
        
        if self.estado == "exito":
            # ... (Lógica de texto de éxito)
            exito_text = FONT_GRANDE.render("HECHIZO EXITOSO!", True, VERDE_JUEGO)
            superficie.blit(exito_text, (WIDTH // 2 - exito_text.get_width() // 2, HEIGHT - 200))
            if self.mensaje_efectividad:
                efectividad_text = FONT_MEDIANA_JUEGO.render(self.mensaje_efectividad, True, self.color_efectividad)
                superficie.blit(efectividad_text, (WIDTH // 2 - efectividad_text.get_width() // 2, HEIGHT - 160))
        elif self.estado == "error":
            # ... (Lógica de texto de error)
            error_text = FONT_GRANDE.render("HECHIZO INVÁLIDO", True, ROJO)
            superficie.blit(error_text, (WIDTH // 2 - error_text.get_width() // 2, HEIGHT - 200))
        elif self.estado == "sin_mana":
            # ... (Lógica de texto de sin mana)
            mana_text = FONT_GRANDE.render("MANA INSUFICIENTE!", True, AZUL)
            superficie.blit(mana_text, (WIDTH // 2 - mana_text.get_width() // 2, HEIGHT - 200))
        elif self.estado == "game_over":
            # ... (Lógica de texto de game over)
            game_over_text = FONT_GRANDE.render("GAME OVER!", True, ROJO)
            superficie.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 50))
            stats_text = FONT_MEDIANA_JUEGO.render(f"Puntuacion final: {self.jugador.puntos}", True, AMARILLO)
            superficie.blit(stats_text, (WIDTH // 2 - stats_text.get_width() // 2, HEIGHT // 2))
            combo_text = FONT_MEDIANA_JUEGO.render(f"Combo maximo: {self.jugador.combos.max_combo}", True, NARANJA_COMBO)
            superficie.blit(combo_text, (WIDTH // 2 - combo_text.get_width() // 2, HEIGHT // 2 + 40))
            enemigos_text = FONT_MEDIANA_JUEGO.render(f"Enemigos derrotados: {self.jugador.enemigos_derrotados}", True, BLANCO)
            superficie.blit(enemigos_text, (WIDTH // 2 - enemigos_text.get_width() // 2, HEIGHT // 2 + 80))
            reinicio_text = FONT_PEQUENA_JUEGO.render("Presiona ESC para volver al menu", True, VERDE_JUEGO)
            superficie.blit(reinicio_text, (WIDTH // 2 - reinicio_text.get_width() // 2, HEIGHT // 2 + 120))
        
        if time.time() - self.tiempo_mensaje < 3 and self.mensaje_experiencia:
            exp_text = FONT_MEDIANA_JUEGO.render(self.mensaje_experiencia, True, AMARILLO)
            superficie.blit(exp_text, (WIDTH // 2 - exp_text.get_width() // 2, HEIGHT - 240))