import tkinter as tk
import random

class PlayerLane:
    def __init__(self, root, canvas, player_id, x_start, width, height, color, controls):
        self.root = root
        self.canvas = canvas
        self.player_id = player_id
        self.x_start = x_start
        self.width = width
        self.height = height
        self.controls = controls  # (left_key, right_key)
        
        self.score = 0
        self.game_running = True
        
        # Draw Lane Background
        self.canvas.create_rectangle(x_start, 0, x_start + width, height, fill="#333333", outline="gray")
        
        # Draw Lane Borders
        self.canvas.create_line(x_start + 10, 0, x_start + 10, height, fill="white", width=2)
        self.canvas.create_line(x_start + width - 10, 0, x_start + width - 10, height, fill="white", width=2)
        
        # Create Player Car
        self.car_w = 40
        self.car_h = 60
        start_x = x_start + (width - self.car_w) / 2
        start_y = height - 100
        self.car = self.canvas.create_rectangle(start_x, start_y, start_x + self.car_w, start_y + self.car_h, fill=color, outline="white")
        
        # Create Obstacle
        self.obstacle = self.canvas.create_rectangle(0, -100, 0, -100, fill="red", outline="black")
        self.reset_obstacle()
        
        # Score Label
        self.score_label = self.canvas.create_text(x_start + width/2, 30, text=f"P{player_id}: 0", fill="white", font=("Arial", 16, "bold"))
        
        # Bind Controls
        self.root.bind(controls[0], self.move_left)
        self.root.bind(controls[1], self.move_right)
        
        # Start Game Loop for this lane
        self.loop()

    def move_left(self, event):
        if not self.game_running: return
        coords = self.canvas.coords(self.car)
        # Check left boundary (x_start + margin)
        if coords[0] > self.x_start + 15:
            self.canvas.move(self.car, -20, 0)

    def move_right(self, event):
        if not self.game_running: return
        coords = self.canvas.coords(self.car)
        # Check right boundary (x_start + width - margin)
        if coords[2] < self.x_start + self.width - 15:
            self.canvas.move(self.car, 20, 0)

    def reset_obstacle(self):
        obs_w = 40
        obs_h = 40
        # Random Position within lane margins
        min_x = self.x_start + 15
        max_x = self.x_start + self.width - 15 - obs_w
        new_x = random.randint(int(min_x), int(max_x))
        self.canvas.coords(self.obstacle, new_x, -100, new_x + obs_w, -100 + obs_h)

    def loop(self):
        if not self.game_running: return
        
        # Increase speed based on score
        speed = 10 + (self.score // 5)
        if speed > 25: speed = 25
        
        self.canvas.move(self.obstacle, 0, speed)
        
        # Get Coordinates
        ox1, oy1, ox2, oy2 = self.canvas.coords(self.obstacle)
        cx1, cy1, cx2, cy2 = self.canvas.coords(self.car)
        
        # Collision Detection
        if (ox1 < cx2 and ox2 > cx1 and oy2 > cy1 and oy1 < cy2):
            self.game_over()
            return

        # Reset Obstacle if it passes bottom
        if oy1 > self.height:
            self.reset_obstacle()
            self.score += 1
            self.canvas.itemconfig(self.score_label, text=f"P{self.player_id}: {self.score}")

        self.root.after(50, self.loop)

    def game_over(self):
        self.game_running = False
        self.canvas.create_text(self.x_start + self.width/2, self.height/2, text="GAME OVER", fill="yellow", font=("Arial", 24, "bold"))


# --- Main Setup ---
root = tk.Tk()
root.title("Multiplayer Arcade Collection")

WIDTH = 800
HEIGHT = 600

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# Create Player 1 Lane (Left Side) - Controls: 'a' and 'd'
player1 = PlayerLane(root, canvas, 1, 0, WIDTH/2, HEIGHT, "blue", ("<a>", "<d>"))

# Create Player 2 Lane (Right Side) - Controls: 'Left' and 'Right' arrows
player2 = PlayerLane(root, canvas, 2, WIDTH/2, WIDTH/2, HEIGHT, "orange", ("<Left>", "<Right>"))

root.mainloop()