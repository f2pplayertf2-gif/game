import arcade
from pyglet.graphics import Batch
# from game_view import StartView

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Космический спасатель"


class EndView(arcade.View):
    def __init__(self):
        super().__init__()
        self.defeat_bg = arcade.load_texture(
            "assets/sprites/defeat_bg.png",
        )
        self.win_bg = arcade.load_texture(
            "assets/sprites/victory_bg.png",
        )

        self.batch = Batch()

        self.blue_button = arcade.Sprite("assets/sprites/button.png", scale=2.2)
        self.button_list = arcade.SpriteList()
        self.blue_button.center_x = 400
        self.blue_button.center_y = 200
        self.blue_button_list = arcade.SpriteList()

        self.red_button = arcade.Sprite(
            ":resources:/gui_basic_assets/button/red_normal.png",
        )
        self.red_button_list = arcade.SpriteList()
        self.red_button.center_x = 400
        self.red_button.center_y = 200
        self.red_button_list = arcade.SpriteList()

        self.blue_button_list.append(self.blue_button)
        self.red_button_list.append(self.red_button)

        #self.win = False
        #self.final_win = True

        if self.win == True:
            if self.final_win == True:
                self.button_game_win = arcade.Text(
                    "выйти в главное меню",
                    SCREEN_WIDTH / 2,
                    SCREEN_HEIGHT // 3,
                    arcade.color.WHITE, 24,
                    anchor_x="center", anchor_y="center",
                    bold=True,
                    batch=self.batch,
                )

                self.game_win = arcade.Text(
                    "Вы Прошли игру!",
                    SCREEN_WIDTH / 2,
                    SCREEN_HEIGHT // 1.25,
                    arcade.color.YELLOW, 24,
                    anchor_x="center", anchor_y="center",
                    bold=True,
                    batch=self.batch,
                )

                self.blue_button_list.draw()

            else:
                self.level_win = arcade.Text(
                    "Перейти на следуюющий уровень",
                    SCREEN_WIDTH / 2,
                    SCREEN_HEIGHT // 3,
                    arcade.color.WHITE, 24,
                    anchor_x="center", anchor_y="center",
                    bold=True,
                    batch=self.batch,
                )

                self.button_level_win = arcade.Text(
                    "Вы прошли уровень!",
                    SCREEN_WIDTH / 2,
                    SCREEN_HEIGHT // 1.25,
                    arcade.color.WHITE, 24,
                    anchor_x="center", anchor_y="center",
                    bold=True,
                    batch=self.batch,
                )

                self.blue_button_list.draw()

        else:
            arcade.draw_texture_rect(
                self.defeat_bg,
                arcade.rect.XYWH(
                    SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2,
                    SCREEN_WIDTH,
                    SCREEN_HEIGHT,
                ),
            )

            self.level_defeat = arcade.Text(
                "Вы проиграли",
                SCREEN_WIDTH / 2,
                SCREEN_HEIGHT // 1.25,
                arcade.color.RED, 24,
                anchor_x="center", anchor_y="center",
                bold=True,
                batch=self.batch,
            )

            self.buton_level_defeat = arcade.Text(
                "Начать заново",
                SCREEN_WIDTH / 2,
                SCREEN_HEIGHT // 3,
                arcade.color.DARK_BLUE, 23,
                anchor_x="center", anchor_y="center",
                bold=True,
                batch=self.batch,
            )

    def on_draw(self):
        if self.win == True:
            arcade.draw_texture_rect(
                self.win_bg,
                arcade.rect.XYWH(
                    SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2,
                    SCREEN_WIDTH,
                    SCREEN_HEIGHT,
                ),
            )

            self.blue_button_list.draw()

            self.batch.draw()

        else:
            arcade.draw_texture_rect(
                self.defeat_bg,
                arcade.rect.XYWH(
                    SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2,
                    SCREEN_WIDTH,
                    SCREEN_HEIGHT,
                ),
            )

            self.red_button_list.draw()

            self.batch.draw()


window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, "Космический спасатель")
window.show_view(EndView())
arcade.run()
