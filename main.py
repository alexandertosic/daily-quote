import pygame
import dynamic_font
import requests
from random import randint
from math import ceil
from pathlib import Path

pygame.init()

screen = pygame.display.set_mode((1600, 900), pygame.NOFRAME)
border = 30
center = (screen.get_width() // 2, screen.get_height() // 2)
pygame.display.set_caption("Daily Quote")

close_size = (200, 70)
close_border_width = 10
close_margin = 10
close_rect = pygame.Rect(
    screen.get_width() - border - close_size[0] - close_margin,
    screen.get_height() - border - close_size[1] - close_margin,
    close_size[0],
    close_size[1]
)


font_path = Path(__file__).parent / "fonts" / "Mont-Heavy.otf"
font = dynamic_font.DynamicFont(str(font_path))


# Get the daily quote 
def get_quote():
    try:
        response = requests.get("https://zenquotes.io/api/today", timeout=12)
        response.raise_for_status()
        data = response.json()[0]
        loaded_quote = data["q"] + " - " + data["a"]
        return loaded_quote
    except Exception as e:
        return f"Error loading quote. Please check your internet connection. Error type: '{type(e).__name__}'."


# Format the quote to fit the screen
def render_quote(quote, font_renderer, color) -> pygame.Surface:

    # Render and check if it fits
    surf = font_renderer.render(text=quote, size=60, color=color)
    width_factor = ceil(surf.get_width() / 1280) # How many times wider it is than 1280px

    if width_factor > 1:
        length = len(quote)
        div_distance = length / width_factor
        divs = [round((i+1) * div_distance) for i in range(width_factor-1)] # Divides string into divs (approximation for line breaks)

        # This loop places line breaks between words the next whitespace after each div
        listed_quote = list(quote)
        newline_next = False # Decides whether the next space should be a newline
        for index, letter in enumerate(listed_quote):
            if index in divs:
                newline_next = True
            if letter == " " and newline_next:
                newline_next = False
                listed_quote[index] = "\n"
        quote = "".join(listed_quote)

        surf = font_renderer.render(text=quote, size=60, color=color)

    return surf


# Generate a random color that fits the app
def get_color(min=0, max=255):
    return [randint(min, max) for i in range(3)]


gradient = dynamic_font.gradient([get_color(min=0, max=160) for i in range(3)], randint(0, 90))

text_surf = render_quote(get_quote(), font, gradient)
text_rect = text_surf.get_rect(center=center)

background_color = get_color(min=100, max=240)
credits = font.render(text="Quotes provided by ZenQuotes API: https://zenquotes.io", size=20, color=(0,0,0))

close_text = font.render(text="Close", size=30, color=(0,0,0))
close_text_rect = close_text.get_rect(center=(close_rect.centerx, close_rect.centery + 8))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Background and border
    screen.fill(background_color)  # Fill the screen
    pygame.draw.rect(surface=screen, color=(0,0,0), rect=(0, 0,screen.get_width(), screen.get_height()), width=border)
        
    # Credits
    screen.blit(credits, (border + 20, screen.get_height() - border - credits.get_height() + 2))

    # Close button
    pygame.draw.rect(screen, (200, 0, 0), close_rect)
    screen.blit(close_text, close_text_rect)
    pygame.draw.rect(screen, (255, 0, 0), close_rect, width=close_border_width)
    if close_rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        running = False

    # Quote
    screen.blit(text_surf, text_rect)

    pygame.display.flip()  # Update the display

pygame.quit()