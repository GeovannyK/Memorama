import pygame
import random
import time

# Inicializa pygame
pygame.init()

# Define colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
AZUL = (0, 0, 255)
NARANJA = (255, 165, 0)
ROJO_CARMIN = (150, 0, 24)
VERDE = (0, 255, 0)
GRIS_CLARO = (200, 200, 200)

# Tamaño de la ventana
ANCHO = 650
ALTO = 570
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Memorama")

# Fuente para textos
def fuente_personalizada(tamaño):
    return pygame.font.SysFont("comicsansms", tamaño)

# Clase para la carta
class Carta:
    def __init__(self, x, y, valor):
        self.x = x
        self.y = y
        self.ancho = 100
        self.alto = 100
        self.valor = valor
        self.volteada = False
        self.encontrada = False
    
    def dibujar(self, pantalla):
        if self.volteada or self.encontrada:
            font = pygame.font.SysFont(None, 60)
            texto = font.render(str(self.valor), True, NEGRO)
            pygame.draw.rect(pantalla, BLANCO, (self.x, self.y, self.ancho, self.alto))
            pantalla.blit(texto, (self.x + 30, self.y + 30))
        else:
            pygame.draw.rect(pantalla, NARANJA, (self.x, self.y, self.ancho, self.alto))

# Pantalla de inicio
def pantalla_inicio():
    clock = pygame.time.Clock()
    animacion = True
    tamaño_texto = 50
    aumentando = True
    while True:
        pantalla.fill(GRIS_CLARO)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = evento.pos
                if 250 < mouse_x < 400 and 300 < mouse_y < 350:
                    return  # Comienza el juego



        font = fuente_personalizada(tamaño_texto)
        texto = font.render("NUMERAMA", True, ROJO_CARMIN)
        pantalla.blit(texto, (ANCHO // 2.1 - 130, 150))
        
        font_start = fuente_personalizada(40)
        texto_start = font_start.render("Start", True, NEGRO)
        pantalla.blit(texto_start, (ANCHO // 2 - 50, 300))

        pygame.display.flip()
        clock.tick(10)

# Crear una lista de cartas
def generar_cartas():
    valores = [1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5, 6]  # Los valores de las cartas (duplicados)
    random.shuffle(valores)  # Mezclar los valores para aleatoriedad
    cartas = []
    for i in range(4):
        for j in range(3):
            carta = Carta(i * 150 + 50, j * 150 + 50, valores.pop())  # Crear una carta
            cartas.append(carta)
    return cartas

# Juego principal
def juego():
    cartas = generar_cartas()
    cartas_seleccionadas = []
    tiempo_espera = 0  # Guarda el tiempo de espera para voltear cartas incorrectas
    tiempo_inicio = None
    ejecutando = True
    
    while ejecutando:
        pantalla.fill(BLANCO)
        tiempo_actual = pygame.time.get_ticks()
        
        if tiempo_inicio:
            tiempo_transcurrido = (tiempo_actual - tiempo_inicio) // 1000
            if tiempo_transcurrido >= 5:
                fuente_perdida = fuente_personalizada(5)
                texto_perdida = fuente_perdida.render("YOU LOSE", True, ROJO_CARMIN)
                pantalla.blit(texto_perdida, (ANCHO // 100, ALTO // 30))
                pygame.display.flip()
                time.sleep(2)
                return
        
        if len(cartas_seleccionadas) == 2 and tiempo_espera > 0 and tiempo_actual > tiempo_espera:
            if cartas_seleccionadas[0].valor != cartas_seleccionadas[1].valor:
                cartas_seleccionadas[0].volteada = False
                cartas_seleccionadas[1].volteada = False
            cartas_seleccionadas.clear()
            tiempo_espera = 0
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if not tiempo_inicio:
                    tiempo_inicio = pygame.time.get_ticks()
                if len(cartas_seleccionadas) < 2:
                    mouse_x, mouse_y = evento.pos
                    for carta in cartas:
                        if (carta.x < mouse_x < carta.x + carta.ancho and 
                            carta.y < mouse_y < carta.y + carta.alto and 
                            not carta.volteada and 
                            not carta.encontrada):  
                            carta.volteada = True
                            cartas_seleccionadas.append(carta)
                
                if len(cartas_seleccionadas) == 2:
                    if cartas_seleccionadas[0].valor == cartas_seleccionadas[1].valor:
                        cartas_seleccionadas[0].encontrada = True
                        cartas_seleccionadas[1].encontrada = True
                        cartas_seleccionadas.clear()
                    else:
                        tiempo_espera = tiempo_actual + 1000  # 1 segundo de espera para voltear
        
        for carta in cartas:
            carta.dibujar(pantalla)
        
        if all(carta.encontrada for carta in cartas):
            fuente_win = fuente_personalizada(60)
            texto_win = fuente_win.render("YOU WIN", True, VERDE)
            pantalla.blit(texto_win, (ANCHO // 2 - 100, ALTO - 50))
            pygame.display.flip()
            time.sleep(2)
            return
        
        pygame.display.flip()

# Ejecutar juego
pantalla_inicio()
juego()
pygame.quit()