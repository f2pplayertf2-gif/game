import arcade
from pyglet.graphics import Batch

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Космический спасатель"


class StartView(arcade.View):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture(
            "assets/sprites/menu_background.png",
        )

        self.batch = Batch()

        self.button = arcade.Sprite("assets/sprites/button.png", 0.5)
        self.button_list = arcade.SpriteList()
        self.button.center_x = 400
        self.button.center_y = 200
        self.button_list.append(self.button)

        self.title_text = arcade.Text(
            "Космический спасатель", 400, 500,
            arcade.color.WHITE, 32,
            anchor_x="center",
            batch=self.batch,
        )

        self.play_text = arcade.Text(
            "ИГРАТЬ",
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT // 3,
            arcade.color.LIGHT_GRAY, 24,
            anchor_x="center", anchor_y="center",
            bold=True,
            batch=self.batch,
        )

    def on_draw(self):
        self.clear()

        arcade.draw_texture_rect(
            self.texture,
            arcade.rect.XYWH(
                SCREEN_WIDTH // 2,
                SCREEN_HEIGHT // 2,
                SCREEN_WIDTH,
                SCREEN_HEIGHT,
            ),
        )

        self.button_list.draw()

        self.batch.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            hits = arcade.get_sprites_at_point((x, y), self.button_list)
            if hits:
                with open("menu_view.py") as f:
                    exec(f.read())


window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, "Космический спасатель")
window.show_view(StartView())
arcade.run()
