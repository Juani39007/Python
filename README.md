# SpaceInvaders_PyGame

Juego arcade 2D desarrollado en Python con [Pygame](https://www.pygame.org/). Actualmente es un prototipo de esquivar obstáculos que servirá de base para un juego de tipo *shoot 'em up* espacial.

## Características

- Ventana de 800×600 a 60 FPS.
- **Pantalla inicial** para elegir **1 o 2 jugadores**.
- Hasta **dos jugadores** en el mismo teclado:
  - Jugador 1 (azul): se mueve con las **flechas**.
  - Jugador 2 (naranja): se mueve con **W A S D** (más lento).
- **Obstáculos** que caen desde la parte superior:
  - Aparecen inicialmente cada 500 ms en una posición horizontal aleatoria.
  - Color y velocidad aleatorios.
  - Se eliminan al salir de la pantalla.
- **Puntuación**: +1 por cada obstáculo esquivado que sale de la pantalla.
- **Pausa** con la tecla ESC.
- **Tiempo de supervivencia** en segundos, que se congela en pausa y en Game Over.
- **Dificultad progresiva**: cada 10 puntos los obstáculos aparecen 50 ms antes (mínimo 150 ms).
- **Velocidad ajustable** del jugador 1 con + y − (entre 2 y 12).
- **Récord de puntuación** (*High Score*) que se conserva entre partidas.
- **Ranking guardado en `scores.txt`**: al terminar se pide el nombre y la pantalla inicial muestra el TOP 5.
- **Sistema de vidas**: cada jugador tiene 3 vidas y 2 s de invulnerabilidad (parpadeo) tras cada impacto.
- **Power-ups** cada 8 s: velocidad temporal (S), vida extra (L) o escudo de invulnerabilidad (I).
- **Game Over** cuando todos los jugadores activos se quedan sin vidas.
- **Reinicio** de la partida con la tecla R tras el Game Over.
- Configuración centralizada en `config.py` (tamaño, FPS, colores, velocidades, frecuencia de aparición).

## Estructura

| Archivo        | Descripción                                             |
|----------------|---------------------------------------------------------|
| `main.py`      | Inicialización, bucle principal, colisiones y HUD.      |
| `config.py`    | Constantes del juego.                                   |
| `player.py`    | Clase `Player`: movimiento (flechas / WASD) y dibujado. |
| `obstacle.py`  | Clase `Obstacle`: creación aleatoria, caída y dibujado. |
| `powerup.py`   | Clase `PowerUp`: objetos especiales y sus efectos.      |
| `scores.py`    | Lectura y guardado de récords en `scores.txt`.          |

## Requisitos e instalación

- Python 3.8+
- Pygame

```bash
pip install pygame
python main.py
```

## Controles

| Acción                 | Jugador 1 | Jugador 2 |
|------------------------|-----------|-----------|
| Mover arriba/abajo     | ↑ / ↓     | W / S     |
| Mover izquierda/derecha| ← / →     | A / D     |
| Pausar / continuar     | ESC       | ESC       |
| Reiniciar (en Game Over) | R       | R         |
| Velocidad + / −        | + / −     | —         |
| Elegir jugadores (inicio) | 1 / 2  | —         |
| Escribir nombre (fin)  | Teclado + ENTER | — |
| Salir                  | Cerrar ventana | |

## Retos

### Reto 1 — Límites de pantalla

Los dos jugadores ya no pueden salir de la ventana por ninguno de los cuatro lados.

- Se añadió el método `Player.keep_inside_screen()`, que usa `self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))` para recolocar el rectángulo del jugador dentro de la pantalla.
- Se llama al final de `moveArrows()` y de `moveWASD()`, así que funciona para ambos jugadores.

### Reto 2 — Tamaños aleatorios

Cada obstáculo tiene ahora un tamaño aleatorio entre 20 y 70 píxeles.

- Se añadieron las constantes `OBSTACLE_MIN_SIZE` y `OBSTACLE_MAX_SIZE` en `config.py`.
- En `Obstacle.__init__()` el tamaño se calcula con `random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)`.
- La posición horizontal se sigue eligiendo con `random.randint(0, WIDTH - size)`, que usa el tamaño real del obstáculo, así que siempre aparece completamente dentro del ancho de la ventana.

### Reto 3 — Colisión del segundo jugador

La partida termina ahora cuando un obstáculo golpea a **cualquiera** de los dos jugadores.

- En el bucle de actualización de obstáculos de `main.py`, la condición de colisión pasa a ser `player.rect.colliderect(obstacle.rect) or player2.rect.colliderect(obstacle.rect)`.
- Se actualizó la lista de características para reflejar el nuevo comportamiento.

### Reto 4 — Pausar el juego

Al pulsar **ESC** el juego se detiene y aparece el mensaje **PAUSE** en el centro de la pantalla. Al pulsar ESC de nuevo, continúa.

- Nueva variable `paused` en `main.py`, que se alterna en el evento `KEYDOWN` con `pygame.K_ESCAPE` (solo si la partida no ha terminado).
- La lógica de actualización solo se ejecuta si `not game_over and not paused`, por lo que durante la pausa los jugadores no se mueven, los obstáculos no caen y no aparecen nuevos.
- Se guarda el instante de inicio de la pausa (`pause_start_time`) y, al reanudar, se suma el tiempo pausado a `last_obstacle_spawn_time`. Así el temporizador de aparición no "cuenta" el tiempo en pausa y no surge un obstáculo justo al continuar.
- El mensaje se dibuja tras el resto de elementos, de modo que el jugador sigue viendo la escena congelada.

### Reto 5 — Reiniciar la partida

Cuando aparece **Game Over**, se muestra el aviso *Press R to restart*. Al pulsar **R** empieza una nueva partida sin cerrar el programa (desde el Reto 10, pasando antes por la pantalla de selección de jugadores).

- `Player` guarda su posición inicial en `self.start_position` y tiene un nuevo método `reset_position()` que la restaura con `self.rect.topleft = self.start_position`.
- En `main.py`, el evento `KEYDOWN` con `pygame.K_r` (solo si `game_over` es verdadero):
  - pone la puntuación a cero,
  - vacía la lista de obstáculos,
  - devuelve a los dos jugadores a su posición inicial,
  - reinicia el temporizador de aparición de obstáculos,
  - y vuelve a poner `game_over = False`.

### Reto 6 — Tiempo de supervivencia

Debajo de la puntuación se muestra `Time: Ns`, los segundos que llevan sobreviviendo los jugadores.

- Nueva variable `game_start_time`, con el instante (`pygame.time.get_ticks()`) en que empezó la partida.
- `survival_time = (current_time - game_start_time) // 1000` se calcula **solo dentro del bloque de actualización** (`not game_over and not paused`), así que el valor mostrado se congela automáticamente en Game Over.
- Al salir de la pausa, el tiempo pausado se suma también a `game_start_time`, de modo que el contador continúa donde se quedó en lugar de saltar.
- Al reiniciar con R, `game_start_time` vuelve al instante actual y `survival_time` a cero.

### Reto 7 — Dificultad progresiva

Cada 10 puntos los obstáculos aparecen con más frecuencia: el intervalo de aparición se reduce 50 ms por nivel, sin bajar nunca de 150 ms.

| Puntos  | Intervalo |
|---------|-----------|
| 0–9     | 500 ms    |
| 10–19   | 450 ms    |
| 20–29   | 400 ms    |
| …       | …         |
| 70 o más| 150 ms    |

- Nuevas constantes en `config.py`: `POINTS_PER_DIFFICULTY_LEVEL = 10`, `SPAWN_DELAY_DECREASE = 50` y `MIN_SPAWN_OBSTACLE_DELAY = 150`.
- En cada fotograma, `main.py` calcula:
  - `difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL`
  - `spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, SPAWN_OBSTACLE_DELAY - difficulty_level * SPAWN_DELAY_DECREASE)`
- `max()` garantiza el límite inferior de 150 ms.
- Como el intervalo se deriva directamente de la puntuación, al reiniciar con R (puntuación a cero) la dificultad vuelve sola al nivel inicial.

### Reto 8 — Cambiar velocidad

El jugador 1 aumenta su velocidad con **+** y la reduce con **−**, siempre entre 2 y 12. La velocidad actual se muestra en pantalla como `Speed: N`.

- Nuevas constantes en `config.py`: `PLAYER_MIN_SPEED = 2`, `PLAYER_MAX_SPEED = 12` y `PLAYER_SPEED_STEP = 1`.
- Nuevo método `Player.change_speed(amount)`, que limita el resultado con `max(PLAYER_MIN_SPEED, min(PLAYER_MAX_SPEED, self.speed + amount))`.
- En `main.py` se usa el evento `KEYDOWN`, que se dispara **una sola vez por pulsación** (a diferencia de `key.get_pressed()`, que seguiría sumando mientras la tecla esté mantenida).
- Se aceptan `K_PLUS`/`K_MINUS`, las teclas del teclado numérico (`K_KP_PLUS`/`K_KP_MINUS`) y también el carácter escrito (`event.unicode`), para que funcione con distintas distribuciones de teclado.
- Solo se puede cambiar mientras se juega (no en pausa ni en Game Over).
- Al reiniciar con R, `Player.reset_speed()` devuelve al jugador su velocidad inicial.

### Reto 9 — Récord de puntuación

Junto a la puntuación actual se muestra el récord: `Score: N    High Score: M`.

- Nueva variable `high_score` en `main.py`, inicializada a cero al arrancar el programa.
- Cada vez que la puntuación sube, se actualiza con `high_score = max(high_score, score)`.
- El reinicio con R pone `score` a cero pero **no** toca `high_score`, así que el récord se conserva entre partidas.
- El récord vive en memoria: se pierde al cerrar el programa.

### Reto 10 — Elegir número de jugadores al empezar

Al arrancar, el juego muestra la pantalla *Number of players? — Press 1 or 2*. Solo se aceptan las teclas **1** y **2**; según la elección aparecen uno o dos jugadores.

- Nuevas variables en `main.py`:
  - `selecting_players`: indica si estamos en la pantalla de selección.
  - `num_players`: número de jugadores elegido.
  - `active_players`: lista con los jugadores que participan (`[player]` o `[player, player2]`).
- Mientras `selecting_players` es verdadero, solo se procesan las teclas 1/2 (se comprueba `event.unicode`, así funcionan tanto la fila de números como el teclado numérico). No funcionan la pausa ni el cambio de velocidad.
- Al elegir, se ponen en marcha los temporizadores de aparición y de supervivencia, para que el tiempo pasado en el menú no cuente.
- Las colisiones, el dibujado y el reinicio recorren `active_players`, y `player2.moveWASD()` solo se llama si hay dos jugadores. Así, en modo de un jugador, el jugador 2 ni se ve ni puede chocar.
- La pantalla de selección hace `continue` tras dibujarse, de modo que no se muestra el HUD hasta que empieza la partida.
- Al reiniciar con R se vuelve a la pantalla de selección, de modo que se puede cambiar el número de jugadores en cada partida.

### Reto 11 — Sistema de vidas

Cada jugador empieza con **3 vidas**. Un impacto le quita una vida en lugar de terminar la partida, y después tiene **2 segundos de invulnerabilidad** (el jugador parpadea) para no perder varias vidas con la misma colisión. La partida termina cuando **todos** los jugadores activos se quedan sin vidas; el jugador que se queda sin vidas desaparece mientras el otro sigue jugando.

- Nuevas constantes en `config.py`: `PLAYER_LIVES = 3`, `INVULNERABILITY_TIME = 2000` y `BLINK_INTERVAL = 100`.
- Nuevos atributos y métodos en `Player`:
  - `lives` e `invulnerable_until` (instante de juego hasta el que no recibe daño).
  - `is_alive()`, `is_invulnerable(now)`, `take_hit(now)` (resta una vida solo si no es invulnerable) y `reset_lives()`.
  - `draw(surface, now)` se salta el dibujado en intervalos alternos mientras es invulnerable, creando el parpadeo.
- En `main.py`, solo los jugadores vivos se mueven, se dibujan y pueden chocar. El marcador muestra `P1 Lives` / `P2 Lives` en el color de cada jugador.
- **Reloj de juego (`game_time`)**: se sustituye `pygame.time.get_ticks()` por un contador propio que suma el `dt` de `clock.tick(FPS)` **solo mientras se está jugando**. Así la invulnerabilidad, la aparición de obstáculos y el tiempo de supervivencia se detienen solos en pausa, menú y Game Over, y ya no hace falta desplazar cada temporizador al reanudar (simplifica lo hecho en los retos 4 y 6).
- Al reiniciar con R se restauran las vidas de ambos jugadores.

### Reto 12 — Objetos especiales (power-ups)

Cada 8 segundos de juego cae un objeto especial (un círculo con una letra, para distinguirlo de los obstáculos cuadrados). El primer jugador vivo que lo toca recibe su efecto:

| Objeto | Color    | Efecto                                                          |
|--------|----------|-----------------------------------------------------------------|
| **S**  | Amarillo | +4 de velocidad durante 5 s.                                    |
| **L**  | Verde    | Recupera una vida (máximo 5).                                   |
| **I**  | Lila     | Escudo: invulnerable durante 5 s (contorno blanco alrededor).   |

- Nueva clase `PowerUp` en el archivo independiente `powerup.py`, con `move()`, `is_off_screen()`, `draw()` y `apply(player, now)`, que aplica el efecto según su tipo (`SPEED`, `LIFE` o `SHIELD`, elegido al azar).
- Nuevas constantes en `config.py`: `POWERUP_SPAWN_DELAY`, `POWERUP_SIZE`, `POWERUP_FALL_SPEED`, `POWERUP_DURATION`, `SPEED_BOOST_AMOUNT` y `PLAYER_MAX_LIVES`.
- Cambios en `Player`:
  - `current_speed()` = velocidad base + `speed_boost`; el movimiento usa ahora esta velocidad.
  - `activate_speed_boost(now)`, `activate_shield(now)`, `add_life()` y `reset_effects()`.
  - `is_invulnerable(now)` también tiene en cuenta el escudo (`has_shield(now)`).
- **Los efectos temporales desaparecen solos**: cada fotograma se llama a `update_effects(game_time)`, que elimina el aumento de velocidad cuando pasa su duración; el escudo se compara directamente con `shield_until`. Como usan `game_time`, el tiempo de los efectos no corre durante la pausa.
- El marcador muestra junto a las vidas los segundos que quedan de cada efecto (`SPEED 3s`, `SHIELD 2s`), y `Speed:` muestra la velocidad real incluyendo el aumento.
- Al reiniciar se eliminan los power-ups de la pantalla y los efectos de los jugadores.

### Reto 13 — Guardar récords en fichero

Los récords se guardan en el archivo `scores.txt`. Al terminar cada partida se pide el nombre del jugador con una entrada de texto hecha en Pygame, y la pantalla inicial muestra las **5 mejores puntuaciones** de mayor a menor.

- Nuevo módulo `scores.py`:
  - `load_scores()` lee el fichero (una línea `nombre;puntos` por partida), ignora líneas mal formadas y devuelve la lista ordenada de mayor a menor con `sort(key=..., reverse=True)`.
  - `top_scores()` devuelve las 5 primeras.
  - `save_score(name, score)` añade una línea al final del fichero (modo `"a"`).
  - La ruta se calcula a partir de la carpeta de `scores.py`, así el fichero se encuentra aunque el juego se lance desde otra carpeta.
- Nuevas constantes en `config.py`: `SCORES_FILE`, `TOP_SCORES_COUNT`, `MAX_NAME_LENGTH` y `DEFAULT_PLAYER_NAME`.
- **Entrada de texto en Pygame** (estado `entering_name` en `main.py`):
  - Cada `KEYDOWN` añade `event.unicode` al nombre (máximo 12 caracteres; el `;` no se admite porque separa nombre y puntos en el fichero).
  - BACKSPACE borra el último carácter y ENTER guarda la puntuación. Si el nombre está vacío se guarda como `Player`.
  - Se dibuja un cursor parpadeante. Mientras se escribe, la tecla R escribe una "r" en lugar de reiniciar; el aviso *Press R to restart* aparece tras guardar.
- Al iniciar el juego se lee el fichero y la pantalla de selección de jugadores muestra el **TOP 5**. Tras guardar se vuelve a leer, así que la nueva puntuación aparece en el ranking al volver a esa pantalla.
- El **High Score** del Reto 9 se inicializa ahora con la mejor puntuación del fichero, de modo que se conserva también entre ejecuciones.
- `scores.txt` se añade a `.gitignore`, ya que son datos locales de cada equipo.

### Reto 14 — Fondo del juego

El fondo negro se cambia por una imagen del espacio del paquete de Kenney.

- Nueva constante `BACKGROUND_IMAGE` en `config.py` con el nombre de la imagen.
- En `main.py` la imagen se carga una vez con `load_image(BACKGROUND_IMAGE, width=WIDTH)`. La imagen es cuadrada, así que al estirarla al ancho de la ventana (800) también mide 800 de alto y cubre toda la ventana.
- En cada fotograma, `screen.fill(BACKGROUND_COLOR)` se sustituye por `screen.blit(background, (0, 0))`.

### Reto 15 — Disparar y destruir meteoritos

El jugador 1 dispara con **ESPACIO** y el jugador 2 con **F**. Si un disparo toca un meteorito, el meteorito desaparece y se suman **5 puntos extra** (esquivarlo sigue dando 1).

- Nueva clase `Bullet` en `bullet.py`: guarda su imagen, su `rect` y su velocidad. `move()` la mueve en vertical y `is_off_screen()` dice si ha salido por arriba o por abajo. La velocidad negativa sube y la positiva baja (la usarán los enemigos en el Reto 19).
- Nuevo método `Player.shoot()`, que crea una bala en la punta de la nave (`rect.top`) con velocidad `-BULLET_SPEED`.
- En `main.py`, cada pulsación de ESPACIO o F (evento `KEYDOWN`) añade una bala a la lista `bullets`. Se usa el evento, y no `key.get_pressed()`, para que salga un disparo por pulsación y no una ráfaga.
- En cada fotograma se mueve cada bala y se comprueba si toca algún meteorito. Si lo toca, se borran los dos y se suman `METEOR_POINTS`. Las balas que salen de la pantalla también se borran.
- El bucle recorre `bullets[:]`, que es una copia de la lista, para poder borrar elementos de la lista original sin saltarse ninguno.
- Nuevas constantes en `config.py`: `BULLET_IMAGE`, `BULLET_SPEED` y `METEOR_POINTS`.

### Reto 16 — Sonidos

Se han añadido tres sonidos: al **disparar**, al **destruir un meteorito** (explosión) y al **recibir daño**.

| Momento                    | Archivo                             |
|----------------------------|-------------------------------------|
| Un jugador dispara         | `assets/Bonus/sfx_laser1.ogg`       |
| Se destruye un meteorito   | `assets/Sounds/explosion.wav`       |
| Un jugador pierde una vida | `assets/Bonus/sfx_shieldDown.ogg`   |

- Los nombres de los archivos están en `config.py` (`SHOOT_SOUND`, `EXPLOSION_SOUND` y `DAMAGE_SOUND`).
- En `main.py` cada sonido se carga una sola vez al empezar con `pygame.mixer.Sound(find_asset(...))`, y se reproduce con `.play()` en el momento adecuado.
- El paquete de Kenney no trae ningún sonido de explosión, así que `explosion.wav` se ha generado con un pequeño script de Python.
- `take_hit()` ya devolvía `True` solo cuando de verdad se pierde una vida (si el jugador es invulnerable devuelve `False`). Se usa para que el sonido de daño suene una vez y no en cada fotograma que el meteorito sigue tocando la nave.

### Reto 17 — Meteoritos que giran y colisiones precisas

Cada meteorito gira mientras cae, y los choques miran los **píxeles reales** de las imágenes en lugar del rectángulo, así que las esquinas transparentes ya no cuentan.

**Giro:**

- Cada `Obstacle` tiene un ángulo (`angle`) y una velocidad de giro aleatoria de 1 a 3 grados por fotograma (`rotation_speed`), que se multiplica por 1 o por -1 para elegir el sentido.
- En `move()` se suma la velocidad al ángulo y se gira la imagen con `pygame.transform.rotate()`.
- Siempre se gira la imagen original (`original_image`), porque si se girara una imagen ya girada se iría estropeando.
- Una imagen girada es más grande (sobresalen las esquinas), así que se guarda el centro antes de girar y el nuevo `rect` se crea en ese mismo centro. Si no, el meteorito se movería de sitio.

**Colisiones precisas:**

- Una máscara (`pygame.mask.from_surface()`) es un mapa de qué píxeles de una imagen son sólidos y cuáles transparentes.
- El jugador, las balas y los meteoritos tienen ahora un atributo `mask`. La del meteorito se vuelve a calcular cada vez que gira.
- En `main.py`, `rect.colliderect()` se cambia por `pygame.sprite.collide_mask(a, b)`, que compara las dos máscaras y solo da choque si se tocan píxeles sólidos.

### Reto 18 — Meteoritos que se parten

Al destruir un meteorito grande (40 píxeles o más) se rompe en **dos trozos de la mitad de tamaño**: uno sale hacia la izquierda y otro hacia la derecha. Los trozos pequeños ya no se rompen.

- El constructor de `Obstacle` acepta ahora tres datos opcionales: `size`, `center` y `speed_x`. Los meteoritos normales no los reciben y salen como antes, pero los trozos reciben su tamaño, la posición del meteorito roto y su velocidad lateral.
- `move()` suma también `speed_x` a la posición horizontal (para los meteoritos normales vale 0).
- Nuevo método `split()`: si el meteorito mide menos de `METEOR_SPLIT_SIZE` devuelve una lista vacía. Si no, devuelve una lista con dos meteoritos nuevos de la mitad de tamaño, uno con velocidad lateral negativa (izquierda) y otro positiva (derecha).
- En `main.py`, al destruir un meteorito se añade `obstacles.extend(obstacle.split())`, que mete los trozos en la lista (o nada, si era pequeño).
- Nuevas constantes en `config.py`: `METEOR_SPLIT_SIZE` y `METEOR_PIECE_SPEED`.

### Reto 19 — Naves enemigas que disparan

Cada 6 segundos aparece una nave enemiga por arriba. Baja despacio moviéndose de lado a lado, rebota en los bordes y dispara láseres rojos hacia abajo. Un disparo la destruye y da **10 puntos**. Si un láser enemigo o la nave tocan al jugador, este pierde una vida.

- Nueva clase `Enemy` en `enemy.py`:
  - `move()`: baja 1 píxel por fotograma y se mueve `speed_x` en horizontal. Si toca un borde, `speed_x` cambia de signo y la nave va hacia el otro lado.
  - `can_shoot(now)`: devuelve `True` si han pasado `ENEMY_SHOOT_DELAY` milisegundos desde su último disparo.
  - `shoot(now)`: crea un `Bullet` en la parte de abajo de la nave con velocidad positiva, así que baja. Se reutiliza la misma clase de las balas del jugador.
  - `is_off_screen()`: dice si la nave ya ha salido por abajo, para borrarla.
- En `main.py`:
  - Nuevas listas `enemies` y `enemy_bullets`, y un temporizador de aparición (`last_enemy_spawn_time`) igual que el de los meteoritos.
  - Las balas del jugador comprueban primero los meteoritos y, si no han tocado ninguno, los enemigos.
  - En cada fotograma se mueve cada enemigo, dispara si le toca y se comprueba si choca con algún jugador.
  - Las balas enemigas se mueven y, si tocan a un jugador, le quitan una vida (`take_hit`), suena el daño y la bala desaparece.
  - Todos los choques nuevos usan `pygame.sprite.collide_mask()`, igual que en el Reto 17.
- Nuevas constantes en `config.py`: imagen, tamaño, velocidad, tiempo de aparición, tiempo entre disparos, imagen y velocidad del láser enemigo y puntos.

### Reto 20 — Fondo en movimiento

El fondo baja poco a poco, y así parece que la nave avanza por el espacio.

- Nueva variable `background_y` en `main.py`: cuánto ha bajado el fondo. En cada fotograma se le suma `BACKGROUND_SPEED` (nueva constante en `config.py`).
- El fondo se dibuja **dos veces**: una en `background_y` y otra justo encima (`background_y - altura`). Cuando el fondo baja, la copia de arriba tapa el hueco que queda en la parte superior.
- Con el operador `%`, cuando `background_y` llega a la altura de la imagen vuelve a 0. En ese momento la imagen se ve igual que al principio, así que no se nota el salto y parece que el fondo no se acaba nunca.
- El fondo no se mueve en pausa ni en Game Over.
