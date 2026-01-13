"""Snake and Ladder game board and logic."""

class Board:
    """Represents the Snake and Ladder game board."""
    
    BOARD_SIZE = 100
    GRID_COLS = 10
    GRID_ROWS = 10
    
    def __init__(self):
        """Initialize the board with snakes and ladders."""
        self.snakes = {
            17: 4,
            54: 31,
            62: 18,
            87: 24,
            93: 73,
            99: 79
        }
        
        self.ladders = {
            2: 38,
            7: 14,
            15: 26,
            21: 42,
            28: 84,
            51: 67,
            72: 91,
            78: 98,
            86: 93
        }
    
    def get_destination(self, position):
        """
        Get the destination after landing on a position.
        
        Args:
            position: Current position on the board (1-100)
            
        Returns:
            New position after encountering snake or ladder
        """
        if position in self.snakes:
            return self.snakes[position]
        elif position in self.ladders:
            return self.ladders[position]
        return position
    
    def is_valid_position(self, position):
        """Check if position is valid on the board."""
        return 1 <= position <= self.BOARD_SIZE
    
    def has_won(self, position):
        """Check if player has reached the winning position."""
        return position == self.BOARD_SIZE


class Player:
    """Represents a player in the game."""
    
    def __init__(self, name, player_id):
        """
        Initialize a player.
        
        Args:
            name: Player's name
            player_id: Unique identifier for the player
        """
        self.name = name
        self.player_id = player_id
        self.position = 0
    
    def move(self, dice_value):
        """
        Move the player by the dice value.
        
        Args:
            dice_value: Value from the dice roll (1-6)
        """
        self.position += dice_value
    
    def reset(self):
        """Reset player to starting position."""
        self.position = 0


class Dice:
    """Represents a dice for the game."""
    
    import random
    
    @staticmethod
    def roll():
        """
        Roll the dice.
        
        Returns:
            Random value between 1 and 6
        """
        import random
        return random.randint(1, 6)
