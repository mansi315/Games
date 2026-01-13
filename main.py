"""Main Snake and Ladder game using Pygame."""

import pygame
import sys
from game.board import Board, Player, Dice


class SnakeLadderGame:
    """Main game class for Snake and Ladder."""
    
    # Display constants
    WINDOW_WIDTH = 1000
    WINDOW_HEIGHT = 900
    FPS = 60
    
    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GRAY = (200, 200, 200)
    LIGHT_GRAY = (240, 240, 240)
    GREEN = (34, 177, 76)
    RED = (220, 20, 60)
    BLUE = (65, 105, 225)
    YELLOW = (255, 215, 0)
    ORANGE = (255, 140, 0)
    
    # Cell size
    CELL_SIZE = 80
    BOARD_OFFSET_X = 50
    BOARD_OFFSET_Y = 50
    
    def __init__(self):
        """Initialize the game."""
        pygame.init()
        self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        pygame.display.set_caption("Snake and Ladder Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Game state
        self.board = Board()
        self.players = [
            Player("Player 1", 1),
            Player("Player 2", 2)
        ]
        self.current_player_idx = 0
        self.dice_value = 0
        self.game_over = False
        self.winner = None
        self.message = "Player 1's turn - Press SPACE to roll dice"
        self.message_timer = 0
        
    def handle_events(self):
        """Handle user input and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.roll_dice()
                elif event.key == pygame.K_r:
                    self.reset_game()
        
        return True
    
    def roll_dice(self):
        """Roll the dice and move the current player."""
        self.dice_value = Dice.roll()
        current_player = self.players[self.current_player_idx]
        
        # Move player
        current_player.move(self.dice_value)
        
        # Check if position exceeds board size
        if current_player.position > self.board.BOARD_SIZE:
            current_player.position = self.board.BOARD_SIZE - (current_player.position - self.board.BOARD_SIZE)
        
        # Check for snake or ladder
        current_player.position = self.board.get_destination(current_player.position)
        
        # Check for win
        if self.board.has_won(current_player.position):
            self.game_over = True
            self.winner = current_player.name
            self.message = f"{self.winner} WINS! Press R to restart"
        else:
            # Switch to next player
            self.current_player_idx = (self.current_player_idx + 1) % len(self.players)
            self.message = f"Rolled {self.dice_value}! {self.players[self.current_player_idx].name}'s turn - Press SPACE"
        
        self.message_timer = 180  # 3 seconds at 60 FPS
    
    def reset_game(self):
        """Reset the game to initial state."""
        self.players = [
            Player("Player 1", 1),
            Player("Player 2", 2)
        ]
        self.current_player_idx = 0
        self.dice_value = 0
        self.game_over = False
        self.winner = None
        self.message = "Player 1's turn - Press SPACE to roll dice"
        self.message_timer = 0
    
    def update(self):
        """Update game state."""
        if self.message_timer > 0:
            self.message_timer -= 1
    
    def draw_board(self):
        """Draw the game board."""
        # Draw cells
        for row in range(self.board.GRID_ROWS):
            for col in range(self.board.GRID_COLS):
                x = self.BOARD_OFFSET_X + col * self.CELL_SIZE
                y = self.BOARD_OFFSET_Y + row * self.CELL_SIZE
                
                pygame.draw.rect(self.screen, self.LIGHT_GRAY, (x, y, self.CELL_SIZE, self.CELL_SIZE))
                pygame.draw.rect(self.screen, self.BLACK, (x, y, self.CELL_SIZE, self.CELL_SIZE), 2)
                
                # Calculate cell number (100 at top-left, 1 at bottom-left, zigzag pattern)
                if row % 2 == 0:
                    cell_num = (self.board.GRID_ROWS - row - 1) * self.board.GRID_COLS + (col + 1)
                else:
                    cell_num = (self.board.GRID_ROWS - row - 1) * self.board.GRID_COLS + (self.board.GRID_COLS - col)
                
                # Draw cell number
                number_text = self.small_font.render(str(cell_num), True, self.BLACK)
                text_rect = number_text.get_rect(topleft=(x + 5, y + 5))
                self.screen.blit(number_text, text_rect)
    
    def get_cell_position(self, cell_num):
        """Get pixel position for a given cell number."""
        # Convert cell number to row and col
        row = (self.board.BOARD_SIZE - cell_num) // self.board.GRID_COLS
        
        if row % 2 == 0:
            col = (cell_num - 1) % self.board.GRID_COLS
        else:
            col = self.board.GRID_COLS - ((cell_num - 1) % self.board.GRID_COLS) - 1
        
        x = self.BOARD_OFFSET_X + col * self.CELL_SIZE + self.CELL_SIZE // 2
        y = self.BOARD_OFFSET_Y + row * self.CELL_SIZE + self.CELL_SIZE // 2
        
        return x, y
    
    def draw_players(self):
        """Draw player tokens on the board."""
        colors = [self.RED, self.BLUE]
        
        for idx, player in enumerate(self.players):
            if player.position > 0:
                x, y = self.get_cell_position(player.position)
                pygame.draw.circle(self.screen, colors[idx], (x, y), 15)
                pygame.draw.circle(self.screen, self.WHITE, (x, y), 15, 2)
                
                # Draw player number
                player_text = self.small_font.render(str(idx + 1), True, self.WHITE)
                text_rect = player_text.get_rect(center=(x, y))
                self.screen.blit(player_text, text_rect)
    
    def draw_snakes_ladders(self):
        """Draw snake and ladder indicators."""
        # Draw snakes in red
        for start, end in self.board.snakes.items():
            start_x, start_y = self.get_cell_position(start)
            end_x, end_y = self.get_cell_position(end)
            pygame.draw.line(self.screen, self.RED, (start_x, start_y), (end_x, end_y), 3)
        
        # Draw ladders in green
        for start, end in self.board.ladders.items():
            start_x, start_y = self.get_cell_position(start)
            end_x, end_y = self.get_cell_position(end)
            pygame.draw.line(self.screen, self.GREEN, (start_x, start_y), (end_x, end_y), 3)
    
    def draw_ui(self):
        """Draw UI elements like scores and messages."""
        y_offset = 750
        
        # Draw player positions
        for idx, player in enumerate(self.players):
            color = (255, 100, 100) if idx == 0 else (100, 100, 255)
            position_text = self.font.render(f"{player.name}: {player.position}", True, color)
            self.screen.blit(position_text, (50, y_offset + idx * 40))
        
        # Draw message
        message_text = self.small_font.render(self.message, True, self.BLACK)
        self.screen.blit(message_text, (50, y_offset + 100))
        
        # Draw instructions
        instructions = self.small_font.render("Press R to restart the game", True, self.GRAY)
        self.screen.blit(instructions, (50, y_offset + 140))
    
    def draw(self):
        """Draw everything on screen."""
        self.screen.fill(self.WHITE)
        self.draw_board()
        self.draw_snakes_ladders()
        self.draw_players()
        self.draw_ui()
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.FPS)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = SnakeLadderGame()
    game.run()
