import customtkinter as ctk
from random import choice
from CTkMessagebox import CTkMessagebox
import config as cfg
from functools import partial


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
                font=font)
            label.place(relx=relx, rely=rely, anchor='c')

        for text, command_key, relx, rely in button_data:
            action = partial(
                controller.handle_command, command_key)
            button = ctk.CTkButton(
                self,
                text=text,
                command=action,
                **cfg.BTN_PARAMS)
            button.place(relx=relx, rely=rely, anchor='c')


class GamePage(ctk.CTkFrame):
    def __init__(self, master, controller, page_name=None):
        super().__init__(master, fg_color=cfg.COLOR_DARK)

        label_data = cfg.GAME_PAGE_DATA['labels']

        for text, color, font, relx, rely in label_data:
            label = ctk.CTkLabel(
                self,
                text=text,
                text_color=color,
                font=font)
            label.place(relx=relx, rely=rely, anchor='c')

        self.entry = ctk.CTkEntry(self, **cfg.ENT_PARAMS)
        self.entry.place(**cfg.ENT_PLACE)

        self.button = ctk.CTkButton(
            self,
            **cfg.BALL_PARAMS,
            command=lambda: controller.handle_command(
                'transfer_data', self.entry.get().strip()))
        self.button.place(**cfg.BALL_PLACE)

    def show_error(self, status):
            error_message = CTkMessagebox(
                app,
                **cfg.MSG_PARAMS,
                message=cfg.ERROR_MESSAGES[status])
            app.wait_window(error_message)
            self.entry.delete(0, 'end')
            self.entry.focus_set()

    def update_ui(self):
        self.entry.delete(0, 'end')
        self.entry.focus_set()
        self.button.configure(
            fg_color=choice(cfg.COLORS),
            hover_color=choice(cfg.COLORS))


class FinalPage(ctk.CTkFrame):
    def __init__(self, master, controller, page_name=None):
        super().__init__(master, fg_color=cfg.COLOR_DARK)

        label = ctk.CTkLabel(
            self,
            **cfg.LBL_PARAMS)
        label.place(**cfg.LBL_PLACE)

        button_data = cfg.FINAL_PAGE_DATA['buttons']

        for text, command_key, relx, rely in button_data:
            action = partial(
                controller.handle_command, command_key)
            button = ctk.CTkButton(
                self,
                text=text,
                command=action,
                **cfg.BTN_PARAMS)
            button.place(relx=relx, rely=rely, anchor='c')


class MessagePage(ctk.CTkFrame):
    def __init__(self, master, controller, page_name=None):
        super().__init__(master, fg_color=cfg.COLOR_DARK)

        self.label = ctk.CTkLabel(self, wraplength=500)
        self.label.place(relx=0.5, rely=0.5, anchor='c')

    def show_answer(self):
        answer = choice(cfg.GAME_MESSAGES['answers'])
        self.label.configure(
            text=f'Шар говорит:\n\n{answer}',
            text_color=cfg.COLOR_LIME,
            font=cfg.FONT_VERY_LARGE)

    def show_message(self, key):
        self.label.configure(
            text=choice(cfg.GAME_MESSAGES[key]),
            text_color=cfg.COLOR_WHITE,
            font=cfg.FONT_MEDIUM)


class MainLogic:
    def check_input(self, user_input):
        if not user_input:
            return 'empty'
        if len(user_input) < 5:
            return 'too_short'
        if not any(c.isalpha() for c in user_input):
            return 'not_alpha'
        if not user_input.endswith('?'):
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
            ("GreetingsPage", StaticPages),
            ("RulesPage", StaticPages),
            ("GamePage", GamePage),
            ("FinalPage", FinalPage),
            ("MessagePage", MessagePage)]

        for page_name, page_class in page_types:
            self.pages[page_name] = page_class(
                self.main_frame, self, page_name)

        self.msg_page = self.pages['MessagePage']
        self.switch_to("GreetingsPage")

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
        if status in cfg.ERROR_MESSAGES:
            self.pages['GamePage'].show_error(status)
        else:
            self.show_result()

    def show_result(self):
        self.msg_page.show_message('waiting')
        self.switch_to('MessagePage')
        self.after(
            3000,
            lambda: self.msg_page.show_answer())
        self.after(
            6000,
            lambda: self.switch_to('FinalPage'))

    def create_game(self):
        self.msg_page.show_message('loading')
        self.switch_to('MessagePage')
        self.pages['GamePage'].update_ui()
        self.after(
            3000,
            lambda: self.switch_to('GamePage'))

    def end_game(self):
        self.msg_page.show_message('farewell')
        self.switch_to('MessagePage')
        self.after(3000, self.destroy)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()