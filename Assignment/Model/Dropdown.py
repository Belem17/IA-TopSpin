import pygame
from Model.Button import Button
from Model.Components.Position import Position


class Dropdown(Button):
    def __init__(self, options, width, height):
        super().__init__(width, height)
        self.options = options
        self.selected_index = 0
        self.is_expanded = False
        self.option_buttons = []
        self.font = pygame.font.SysFont("Arial", 20)
        self.option_font = pygame.font.SysFont("Arial", 16)
        self.option_height = int(height * 0.6)

        for i, option in enumerate(self.options):
            btn = Button(width, height)
            self.option_buttons.append(btn)

    def get_selected_option(self):
        return self.options[self.selected_index]

    def display(self, screen):
        self.buttonRect.topleft = (self.position.x, self.position.y)
        color = (108, 185, 160) if not self.isPressed else (80, 140, 120)
        pygame.draw.rect(screen, color, self.buttonRect, border_radius=10)

        text = self.font.render(self.options[self.selected_index], True, (0, 0, 0))
        text_rect = text.get_rect(center=self.buttonRect.center)
        screen.blit(text, text_rect)

        arrow_char = "▲" if self.is_expanded else "▼"
        arrow = self.font.render(arrow_char, True, (0, 0, 0))
        arrow_rect = arrow.get_rect(
            midright=(self.buttonRect.right - 10, self.buttonRect.centery)
        )
        screen.blit(arrow, arrow_rect)

        if self.is_expanded:
            for i, option in enumerate(self.options):
                y_offset = (
                    self.height if i == 0 else self.height + i * self.option_height
                )
                opt_rect = pygame.Rect(
                    self.position.x,
                    self.position.y + y_offset,
                    self.width,
                    self.option_height,
                )
                pygame.draw.rect(screen, (50, 50, 50), opt_rect)
                pygame.draw.rect(screen, (100, 100, 100), opt_rect, 1)

                opt_text = self.option_font.render(option, True, (255, 255, 255))
                opt_text_rect = opt_text.get_rect(center=opt_rect.center)
                screen.blit(opt_text, opt_text_rect)

    def process(self, board):
        mousePos = pygame.mouse.get_pos()
        self.buttonRect.topleft = (self.position.x, self.position.y)

        if pygame.mouse.get_pressed()[0]:
            if not self.isPressed:
                if self.buttonRect.collidepoint(mousePos):
                    self.is_expanded = not self.is_expanded
                    self.isPressed = True
                elif self.is_expanded:
                    for i in range(len(self.options)):
                        y_offset = (
                            self.height
                            if i == 0
                            else self.height + i * self.option_height
                        )
                        opt_rect = pygame.Rect(
                            self.position.x,
                            self.position.y + y_offset,
                            self.width,
                            self.option_height,
                        )
                        if opt_rect.collidepoint(mousePos):
                            self.selected_index = i
                            self.is_expanded = False
                            break
                    else:
                        self.is_expanded = False
                    self.isPressed = True
        else:
            self.isPressed = False
