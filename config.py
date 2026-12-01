# Game constants
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (0, 0, 0)  # Black background
# Reto 14
BACKGROUND_IMAGE = "darkPurple.png"  # Space image used as background
# Reto 20
BACKGROUND_SPEED = 1  # Pixels per frame that the background moves down
PLAYER_COLOR = (60, 140, 255)  # Blue player
PLAYER_COLOR2 = (255, 140, 60)  # Orange player
PLAYER_SPEED = 6  # Speed of the player movement
PLAYER_MIN_SPEED = 2  # Minimum speed reachable with the - key
PLAYER_MAX_SPEED = 12  # Maximum speed reachable with the + key
PLAYER_SPEED_STEP = 1  # Speed change per key press
PLAYER_LIVES = 3  # Lives each player starts with
INVULNERABILITY_TIME = 2000  # Milliseconds of invulnerability after being hit
BLINK_INTERVAL = 100  # Milliseconds between blinks while invulnerable
PLAYER_MAX_LIVES = 5  # Lives can never go above this value with power-ups

# Power-ups
POWERUP_SPAWN_DELAY = 8000  # Milliseconds of game time between power-ups
POWERUP_SIZE = 30  # Diameter of the power-up in pixels
POWERUP_FALL_SPEED = 3  # Pixels per frame
POWERUP_DURATION = 5000  # Milliseconds that temporary effects (speed, shield) last
SPEED_BOOST_AMOUNT = 4  # Extra speed given by the speed power-up

OBSTACLE_MIN_SIZE = 20  # Minimum obstacle size in pixels
OBSTACLE_MAX_SIZE = 70  # Maximum obstacle size in pixels

OBSTACLES_COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

SPAWN_OBSTACLE_DELAY = 500 #milliseconds

# Increasing difficulty
POINTS_PER_DIFFICULTY_LEVEL = 10  # Every this many points the spawn rate increases
SPAWN_DELAY_DECREASE = 50  # Milliseconds removed from the spawn delay per level
MIN_SPAWN_OBSTACLE_DELAY = 150  # The spawn delay never goes below this value (milliseconds)

# Saved high scores
SCORES_FILE = "scores.txt"  # File where the scores are stored
TOP_SCORES_COUNT = 5  # How many scores are shown on the start screen
MAX_NAME_LENGTH = 12  # Maximum characters of a player name
DEFAULT_PLAYER_NAME = "Player"  # Name saved when the player leaves it empty

# Player Sprites
PLAYER_IMAGE = "playerShip1_blue.png"  # Player 1 ship image
PLAYER2_IMAGE = "playerShip1_orange.png"  # Player 2 ship image
PLAYER_WIDTH =  60  #Width of the player ship image

METEOR_IMAGE = ["meteorBrown_big1.png", "meteorBrown_big2.png", "meteorBrown_big3.png", "meteorGrey_big1.png", "meteorGrey_big2.png", "meteorGrey_big3.png"]  # List of meteor images

#Power-up Sprites
SPEED_POWERUP_IMAGE = "powerupYellow_bolt.png"  # Speed power-up
SHIELD_POWERUP_IMAGE = "pill_green.png"  # Shield power-up
LIFE_POWERUP_IMAGE = "powerupBlue_shield.png"  # Life power-up

# Reto 15
BULLET_IMAGE = "laserBlue01.png"  # Laser image of the player shots
BULLET_SPEED = 10  # Pixels per frame of the shots
METEOR_POINTS = 5  # Extra points for destroying a meteor

# Reto 16
SHOOT_SOUND = "sfx_laser1.ogg"  # Sound when a player shoots
EXPLOSION_SOUND = "explosion.wav"  # Sound when a meteor is destroyed
DAMAGE_SOUND = "sfx_shieldDown.ogg"  # Sound when a player loses a life

# Reto 17
METEOR_MAX_ROTATION = 3  # Maximum degrees a meteor rotates per frame

# Reto 18
METEOR_SPLIT_SIZE = 40  # Meteors of this size or bigger break into two pieces
METEOR_PIECE_SPEED = 2  # Sideways speed of each piece (one goes left and the other right)

# Reto 19
ENEMY_IMAGE = "enemyRed1.png"  # Enemy ship image
ENEMY_WIDTH = 50  # Width of the enemy ship image
ENEMY_SPEED = 2  # Sideways speed of the enemies (pixels per frame)
ENEMY_SPAWN_DELAY = 6000  # Milliseconds between enemies
ENEMY_SHOOT_DELAY = 1500  # Milliseconds between two shots of the same enemy
ENEMY_BULLET_IMAGE = "laserRed01.png"  # Laser image of the enemy shots
ENEMY_BULLET_SPEED = 6  # Pixels per frame of the enemy shots (positive = down)
ENEMY_POINTS = 10  # Points for destroying an enemy
