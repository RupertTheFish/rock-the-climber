import pygame

#C
C_WHITE = (255, 255, 255)
C_BLACK = (0, 0, 0)
C_RED = (255, 0, 0)
C_GREY = (128, 128, 128)
C_YELLOW = (255,255,0)
C_GREEN = (0,128,0)
C_CYAN = (0,0,128)

#E

EVENT_ENEMY = pygame.USEREVENT + 1


ENTITY_SPEED = {
    'Level1Bg0' : 0,
    'Level1Bg1' : 0,
    'Player1' : 2,
    'Player1Shot' : 3,
    'Player2' : 2,
    'Player2Shot' : 3,
    'Enemy1' : 2,
}

ENTITY_HEALTH = {
    'Level1Bg0' : 999,
    'Level1Bg1' : 999,
    'Player1' : 300,
    'Player1Shot' : 1,
    'Player2' : 300,
    'Player2Shot' : 1,
    'Enemy1' : 50,
}

ENTITY_DAMAGE = {
    'Level1Bg0' : 0,
    'Level1Bg1' : 0,
    'Player1' : 1,
    'Player1Shot' : 25,
    'Player2' : 1,
    'Player2Shot' : 25,
    'Enemy1' : 10,
}

ENTITY_SCORE = {
    'Level1Bg0' : 0,
    'Level1Bg1' : 0,
    'Player1' : 0,
    'Player1Shot' : 0,
    'Player2' : 0,
    'Player2Shot' : 0,
    'Enemy1' : 10,
}

ENTITY_SHOT_DELAY = {
    'Player1': 25,
    'Player2': 25,
    'Enemy1': 100,
}

#P

PLAYER_KEY_LEFT = {'Player1': pygame.K_LEFT,
                   'Player2': pygame.K_a}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_RIGHT,
                    'Player2': pygame.K_d}
PLAYER_KEY_SHOOT = {'Player1': pygame.K_RCTRL,
                    'Player2': pygame.K_LCTRL}

#M
MENU_OPTION = ('NEW GAME 1P',
               #'NEW GAME 2P - COMPETITIVE',
               #'NEW GAME 2P - COOPERATIVE',
               'SCORE',
               'EXIT')
#S

SPAWN_TIME = 4000

#W
WIN_WIDTH = 416
WIN_HEIGHT = 780