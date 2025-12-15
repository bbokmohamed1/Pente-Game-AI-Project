import tkinter as tk
from tkinter import messagebox
from pente_board import PenteBoard
from pente_ai import PenteAI


class PenteGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Pente Game - Intelligent AI")
        self.root.configure(bg='#2c3e50')
        
        # Game state
        self.board = PenteBoard(19)
        self.ai = PenteAI(max_depth=2)
        self.current_player = self.board.WHITE
        self.game_mode = None  # 'pvp' or 'pva'
        self.game_over = False
        self.last_move = None
        self.captured_stones = []
        
        # GUI settings
        self.cell_size = 30
        self.margin = 30
        self.stone_radius = 12
        
        self.setup_ui()
        self.show_menu()

    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Info
        left_panel = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Title
        title = tk.Label(left_panel, text="PENTE", font=('Arial', 24, 'bold'), 
                        bg='#34495e', fg='#ecf0f1')
        title.pack(pady=20)
        
        # Game info
        self.info_frame = tk.Frame(left_panel, bg='#34495e')
        self.info_frame.pack(pady=20, padx=20)
        
        # Current player
        tk.Label(self.info_frame, text="Current Player:", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='#ecf0f1').pack()
        self.player_label = tk.Label(self.info_frame, text="WHITE", 
                                     font=('Arial', 16, 'bold'),
                                     bg='#34495e', fg='#ffffff')
        self.player_label.pack(pady=5)
        
        # Separator
        tk.Frame(self.info_frame, height=2, bg='#7f8c8d').pack(fill=tk.X, pady=10)
        
        # Captures
        tk.Label(self.info_frame, text="Captures:", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='#ecf0f1').pack()
        
        self.white_capture_label = tk.Label(self.info_frame, 
                                           text="White: 0 pairs", 
                                           font=('Arial', 11),
                                           bg='#34495e', fg='#ffffff')
        self.white_capture_label.pack(pady=3)
        
        self.black_capture_label = tk.Label(self.info_frame, 
                                           text="Black: 0 pairs", 
                                           font=('Arial', 11),
                                           bg='#34495e', fg='#2c3e50')
        self.black_capture_label.pack(pady=3)
        
        # Game status
        tk.Frame(self.info_frame, height=2, bg='#7f8c8d').pack(fill=tk.X, pady=10)
        self.status_label = tk.Label(self.info_frame, text="", 
                                     font=('Arial', 10),
                                     bg='#34495e', fg='#3498db',
                                     wraplength=180)
        self.status_label.pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(left_panel, bg='#34495e')
        button_frame.pack(pady=20)
        
        self.new_game_btn = tk.Button(button_frame, text="New Game", 
                                      command=self.show_menu,
                                      font=('Arial', 11, 'bold'),
                                      bg='#27ae60', fg='white',
                                      activebackground='#229954',
                                      cursor='hand2', width=15, height=2)
        self.new_game_btn.pack(pady=5)
        
        self.hint_btn = tk.Button(button_frame, text="Get Hint", 
                                 command=self.show_hint,
                                 font=('Arial', 11, 'bold'),
                                 bg='#3498db', fg='white',
                                 activebackground='#2980b9',
                                 cursor='hand2', width=15, height=2)
        self.hint_btn.pack(pady=5)
        
        # Canvas for board
        canvas_frame = tk.Frame(main_frame, bg='#2c3e50')
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        canvas_width = self.board.size * self.cell_size + 2 * self.margin
        canvas_height = self.board.size * self.cell_size + 2 * self.margin
        
        self.canvas = tk.Canvas(canvas_frame, width=canvas_width, 
                               height=canvas_height, bg='#d4a76a',
                               highlightthickness=0)
        self.canvas.pack(padx=10, pady=10)
        
        self.canvas.bind('<Button-1>', self.on_canvas_click)
        self.canvas.bind('<Motion>', self.on_mouse_move)
        
        self.draw_board()

    def show_menu(self):
        # Reset game
        self.board = PenteBoard(19)
        self.current_player = self.board.WHITE
        self.game_over = False
        self.last_move = None
        self.captured_stones = []
        
        # Menu dialog
        menu = tk.Toplevel(self.root)
        menu.title("New Game")
        menu.configure(bg='#34495e')
        menu.geometry("350x250")
        menu.transient(self.root)
        menu.grab_set()
        
        # Center the window
        menu.update_idletasks()
        x = (menu.winfo_screenwidth() // 2) - (menu.winfo_width() // 2)
        y = (menu.winfo_screenheight() // 2) - (menu.winfo_height() // 2)
        menu.geometry(f"+{x}+{y}")
        
        tk.Label(menu, text="Select Game Mode", 
                font=('Arial', 18, 'bold'),
                bg='#34495e', fg='#ecf0f1').pack(pady=30)
        
        def start_pvp():
            self.game_mode = 'pvp'
            menu.destroy()
            self.draw_board()
            self.update_info()
        
        def start_pva():
            self.game_mode = 'pva'
            menu.destroy()
            self.draw_board()
            self.update_info()
        
        tk.Button(menu, text="Player vs Player", command=start_pvp,
                 font=('Arial', 13, 'bold'), bg='#3498db', fg='white',
                 activebackground='#2980b9', cursor='hand2',
                 width=20, height=2).pack(pady=10)
        
        tk.Button(menu, text="Player vs AI", command=start_pva,
                 font=('Arial', 13, 'bold'), bg='#e74c3c', fg='white',
                 activebackground='#c0392b', cursor='hand2',
                 width=20, height=2).pack(pady=10)

    def draw_board(self):
        self.canvas.delete('all')
        
        # Draw grid
        for i in range(self.board.size):
            x = self.margin + i * self.cell_size
            y = self.margin + i * self.cell_size
            
            # Lines
            self.canvas.create_line(self.margin, y, 
                                   self.margin + (self.board.size - 1) * self.cell_size, y,
                                   fill='#8b6f47', width=1)
            self.canvas.create_line(x, self.margin, 
                                   x, self.margin + (self.board.size - 1) * self.cell_size,
                                   fill='#8b6f47', width=1)
        
        # Draw star points
        star_points = [3, 9, 15]
        for r in star_points:
            for c in star_points:
                x = self.margin + c * self.cell_size
                y = self.margin + r * self.cell_size
                self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, 
                                       fill='#8b6f47', outline='#8b6f47')
        
        # Draw stones
        for r in range(self.board.size):
            for c in range(self.board.size):
                cell = self.board.board[r][c]
                if cell != self.board.EMPTY:
                    self.draw_stone(r, c, cell)
        
        # Highlight last move
        if self.last_move:
            r, c = self.last_move
            x = self.margin + c * self.cell_size
            y = self.margin + r * self.cell_size
            self.canvas.create_oval(x - 5, y - 5, x + 5, y + 5,
                                   outline='#e74c3c', width=3)

    def draw_stone(self, row, col, player):
        x = self.margin + col * self.cell_size
        y = self.margin + row * self.cell_size
        
        if player == self.board.WHITE:
            # White stone with gradient effect
            self.canvas.create_oval(x - self.stone_radius, y - self.stone_radius,
                                   x + self.stone_radius, y + self.stone_radius,
                                   fill='white', outline='#d0d0d0', width=2)
            # Shine effect
            self.canvas.create_oval(x - 5, y - 5, x + 3, y + 3,
                                   fill='', outline='#f0f0f0', width=1)
        else:
            # Black stone with gradient effect
            self.canvas.create_oval(x - self.stone_radius, y - self.stone_radius,
                                   x + self.stone_radius, y + self.stone_radius,
                                   fill='#2c3e50', outline='#1a252f', width=2)
            # Shine effect
            self.canvas.create_oval(x - 5, y - 5, x + 3, y + 3,
                                   fill='', outline='#4a5f7f', width=1)

    def on_mouse_move(self, event):
        if self.game_over or not self.game_mode:
            return
        
        # Show preview stone
        col = round((event.x - self.margin) / self.cell_size)
        row = round((event.y - self.margin) / self.cell_size)
        
        if (0 <= row < self.board.size and 0 <= col < self.board.size and 
            self.board.board[row][col] == self.board.EMPTY):
            
            self.canvas.delete('preview')
            x = self.margin + col * self.cell_size
            y = self.margin + row * self.cell_size
            
            # Use stipple pattern for transparency effect instead of alpha
            color = 'white' if self.current_player == self.board.WHITE else '#2c3e50'
            self.canvas.create_oval(x - self.stone_radius, y - self.stone_radius,
                                   x + self.stone_radius, y + self.stone_radius,
                                   fill=color, outline='gray', width=1, 
                                   stipple='gray50', tags='preview')

    def on_canvas_click(self, event):
        if self.game_over or not self.game_mode:
            return
        
        if self.game_mode == 'pva' and self.current_player == self.board.BLACK:
            return  # AI's turn
        
        col = round((event.x - self.margin) / self.cell_size)
        row = round((event.y - self.margin) / self.cell_size)
        
        if not (0 <= row < self.board.size and 0 <= col < self.board.size):
            return
        
        if self.board.board[row][col] != self.board.EMPTY:
            self.status_label.config(text="Cell already occupied!", fg='#e74c3c')
            return
        
        self.make_move(row, col)

    def make_move(self, row, col):
        try:
            captured = self.board.place_stone(row, col, self.current_player)
            self.last_move = (row, col)
            self.captured_stones = captured
            
            self.draw_board()
            
            # Check win
            if self.board.check_win(self.current_player):
                self.game_over = True
                winner = "White" if self.current_player == self.board.WHITE else "Black"
                
                if self.board.captures[self.current_player] >= 5:
                    msg = f"{winner} wins by captures!"
                else:
                    msg = f"{winner} wins by 5 in a row!"
                
                messagebox.showinfo("Game Over", msg)
                self.status_label.config(text=msg, fg='#27ae60')
                return
            
            # Switch player
            self.current_player = self.board.get_opponent(self.current_player)
            self.update_info()
            
            # AI move if needed
            if (self.game_mode == 'pva' and 
                self.current_player == self.board.BLACK and 
                not self.game_over):
                self.root.after(300, self.ai_move)
                
        except ValueError as e:
            self.status_label.config(text=str(e), fg='#e74c3c')

    def ai_move(self):
        self.status_label.config(text="AI is thinking...", fg='#f39c12')
        self.root.update()
        
        move = self.ai.get_best_move(self.board, self.current_player)
        if move:
            row, col = move
            self.make_move(row, col)

    def show_hint(self):
        if self.game_over or not self.game_mode:
            return
        
        self.status_label.config(text="Calculating hint...", fg='#f39c12')
        self.root.update()
        
        move = self.ai.get_best_move(self.board, self.current_player)
        if move:
            row, col = move
            x = self.margin + col * self.cell_size
            y = self.margin + row * self.cell_size
            
            self.canvas.delete('hint')
            self.canvas.create_oval(x - self.stone_radius - 5, 
                                   y - self.stone_radius - 5,
                                   x + self.stone_radius + 5, 
                                   y + self.stone_radius + 5,
                                   outline='#f39c12', width=3, tags='hint')
            
            self.status_label.config(text=f"Hint: Try ({row}, {col})", fg='#f39c12')
            self.root.after(3000, lambda: self.canvas.delete('hint'))

    def update_info(self):
        player_name = "WHITE" if self.current_player == self.board.WHITE else "BLACK"
        player_color = '#ffffff' if self.current_player == self.board.WHITE else '#2c3e50'
        
        self.player_label.config(text=player_name, fg=player_color)
        
        self.white_capture_label.config(
            text=f"White: {self.board.captures[self.board.WHITE]} pairs"
        )
        self.black_capture_label.config(
            text=f"Black: {self.board.captures[self.board.BLACK]} pairs"
        )
        
        if self.captured_stones:
            self.status_label.config(
                text=f"Captured {len(self.captured_stones)} stones!", 
                fg='#e74c3c'
            )
        else:
            self.status_label.config(text="", fg='#3498db')


# ==================== MAIN ====================
if __name__ == "__main__":
    root = tk.Tk()
    app = PenteGUI(root)
    root.mainloop()