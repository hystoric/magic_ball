import customtkinter as ctk
from random import choice
from CTkMessagebox import CTkMessagebox
import config as cfg


class StaticPages(ctk.CTkFrame):
    def __init__(self, master, controller, page_name):
        super().__init__(master, fg_color=cfg.COLOR_DARK)

        page_config = cfg.STATIC_PAGES_DATA[page_name]
        label_data = page_config['labels']
        button_data = page_config['buttons']

        for text, color, font, relx, rely in label_data:
            label = ctk.CTkLabel(
                self,
                text=text,
                text_color=color,
                font=font
            )
            label.place(relx=relx, rely=rely, anchor='c')

        for text, command_key, relx, rely in button_data:
            button = ctk.CTkButton(
                self,
                text=text,
                command=lambda cmd=command_key: \
                    controller.handle_command(cmd),
                **cfg.BTN_PARAMS
            )
            button.place(relx=relx, rely=rely, anchor='c')


class GamePage(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master, fg_color=cfg.COLOR_DARK)
        self.controller = controller

        label_data = cfg.GAME_PAGE_DATA['labels']

        for text, color, font, relx, rely in label_data:
            label = ctk.CTkLabel(
                self,
                text=text,
                text_color=color,
                font=font
            )
            label.place(relx=relx, rely=rely, anchor='c')

        self.entry = ctk.CTkEntry(self, **cfg.ENT_PARAMS)
        self.entry.place(**cfg.ENT_PLACE)

        self.button = ctk.CTkButton(
            self,
            **cfg.BALL_PARAMS,
            command=lambda: controller.handle_command(
                'transfer_data', self.entry.get())
        )
        self.button.place(**cfg.BALL_PLACE)

    def get_status(self, status):
        if status in cfg.ERROR_MESSAGES:
            error_message = CTkMessagebox(
                self.controller,
                **cfg.MSG_PARAMS,
                message=cfg.ERROR_MESSAGES[status]
            )
            self.controller.wait_window(error_message)
            self.entry.delete(0, 'end')
            self.entry.focus_set()
            return

        self.controller.handle_command('show_result')

    def update_game(self):
        self.entry.delete(0, 'end')
        self.entry.focus_set()
        self.button.configure(
            fg_color=choice(cfg.COLORS),
            hover_color=choice(cfg.COLORS)
        )


class FinalPage(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master, fg_color=cfg.COLOR_DARK)

        label = ctk.CTkLabel(
            self,
            **cfg.LBL_PARAMS
        )
        label.place(**cfg.LBL_PLACE)

        button_data = cfg.FINAL_PAGE_DATA['buttons']

        for text, command_key, relx, rely in button_data:
            button = ctk.CTkButton(
                self,
                text=text,
                command=lambda cmd=command_key: \
                    controller.handle_command(cmd),
                **cfg.BTN_PARAMS
            )
            button.place(relx=relx, rely=rely, anchor='c')


class MessagePage(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master, fg_color=cfg.COLOR_DARK)
        self.controller = controller

        self.label = ctk.CTkLabel(self)
        self.label.place(relx=0.5, rely=0.5, anchor='c')

    def update_message(self, key):
        random_txt = choice(cfg.GAME_MESSAGES[key])
        if key == 'answers':
            self.label.configure(
                text=f'Шар говорит:\n\n{random_txt}',
                wraplength = 500,
                text_color=cfg.COLOR_LIME,
                font=cfg.FONT_VERY_LARGE
            )
        else:
            self.label.configure(
                text=random_txt,
                text_color=cfg.COLOR_WHITE,
                font=cfg.FONT_MEDIUM
            )


class MainLogic():
    def check_input(self, user_input):
        cleaned_input = user_input.strip()

        if not cleaned_input:
            return 'empty'
        if len(cleaned_input) < 5:
            return 'too_short'
        if not any(c.isalpha() for c in cleaned_input):
            return 'not_alpha'
        if not cleaned_input.endswith('?'):
            return 'not_question'

        return 'success'

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('the magic ball')
        self.geometry('700x500+700+350')
        self.resizable(False, False)
        self.attributes('-alpha', 0.8)

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(fill='both', expand=True)
        self.logic = MainLogic()

        self.pages = {}
        self.current_frame = None
        page_types = [
            (cfg.STATIC_PAGES_DATA, StaticPages),
            (None, GamePage),
            (None, FinalPage),
            (None, MessagePage),
        ]

        for config_dict, page_class in page_types:
            if config_dict is not None:
                for page_name in config_dict.keys():
                    self.pages[page_name] = page_class(
                        master=self.main_frame,
                        controller=self,
                        page_name=page_name
                    )
            else:
                page_name = page_class.__name__
                self.pages[page_name] = page_class(
                    master=self.main_frame,
                    controller=self
                )
        self.switch_to("GreetingsPage")

        self.msg_page = self.pages['MessagePage']

    def switch_to(self, page_name):
        if self.current_frame:
            self.current_frame.pack_forget()
        self.current_frame = self.pages[page_name]
        self.current_frame.pack(fill="both", expand=True)

    def handle_command(self, target, *args):
        if hasattr(self, target):
            method = getattr(self, target)
            if callable(method):
                method(*args)
                return

        self.switch_to(target)

    def transfer_data(self, user_input):
        status = self.logic.check_input(user_input)
        self.pages['GamePage'].get_status(status)

    def show_result(self):
        self.msg_page.update_message('waiting')
        self.switch_to('MessagePage')
        self.after(
            3000,
            lambda: self.msg_page.update_message('answers')
        )
        self.after(
            6000,
            lambda: self.switch_to('FinalPage')
        )

    def create_game(self):
        self.msg_page.update_message('loading')
        self.switch_to('MessagePage')
        self.pages['GamePage'].update_game()
        self.after(
            3000,
            lambda: self.switch_to('GamePage')
        )

    def end_game(self):
        self.msg_page.update_message('farewell')
        self.switch_to('MessagePage')
        self.after(3000, self.destroy)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()