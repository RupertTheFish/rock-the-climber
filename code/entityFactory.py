import random

from code.background import Background
from code.const import WIN_WIDTH, WIN_HEIGHT
from code.enemy import Enemy
from code.player import Player


class EntityFactory:
    # Never with __init__
    @staticmethod
    def get_entity(entity_name: str, position=(0,0)):
        match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(7):
                    list_bg.append(Background(f'Level1Bg0', (0,0)))
                    #list_bg.append(Background(f'Level1Bg0', (0, WIN_HEIGHT)))
                return list_bg
            case 'Player1':
                return Player(f'Player1', (WIN_WIDTH/ 2, 10))
            case 'Player2':
                return Player(f'Player2', (WIN_WIDTH / 2, 10))
            case 'Enemy1':
                return Enemy(f'Enemy1', (random.randint(40,WIN_WIDTH-40),WIN_HEIGHT))

