COLOR_DARK = '#0d0a0c'
COLOR_LIME = '#99ff66'
COLOR_BLACK = '#000000'
COLOR_WHITE = '#ffffff'

FONT_VERY_LARGE = ('Constantia', 35, 'bold')
FONT_LARGE = ('Constantia', 30)
FONT_MEDIUM = ('Constantia', 25)
FONT_SMALL = ('Constantia', 20)

ENT_PARAMS = {
    'width': 500,
    'height': 30,
    'border_width': 0,
    'corner_radius': 40,
    'justify': 'c',
    'font': FONT_LARGE
}

ENT_PLACE = {
    'relx': 0.5,
    'rely': 0.28,
    'anchor': 'c'
}

BALL_PARAMS = {
    "text": '',
    "width": 200,
    "height": 200,
    "corner_radius": 100,
    "fg_color": 'red',
    "hover_color": 'red',
}

BALL_PLACE = {
    'relx': 0.5,
    'rely': 0.7,
    'anchor': 'c'
}

LBL_PARAMS = {
    'text': 'Хочешь сыграть снова?',
    'text_color': COLOR_WHITE,
    'font': FONT_LARGE
}

LBL_PLACE = {
    'relx': 0.5,
    'rely': 0.4,
    'anchor': 'c'
}

BTN_PARAMS = {
    'height': 50,
    'width': 50,
    'corner_radius': 25,
    'fg_color': COLOR_LIME,
    'hover_color': COLOR_WHITE,
    'text_color': COLOR_BLACK,
    'font': FONT_SMALL
}

MSG_PARAMS = {
    'width': 300,
    'height': 150,
    'title': 'Ошибочка',
    'icon': 'info',
    'justify': 'center',
    'button_color': COLOR_WHITE,
    'button_hover_color': COLOR_LIME,
    'button_text_color': COLOR_BLACK
}

STATIC_PAGES_DATA = {
    'GreetingsPage': {
        'labels': [
            ('Приветствую тебя!', COLOR_WHITE, FONT_LARGE, 0.5, 0.2),
            ('Я - Магический шар', COLOR_LIME, FONT_LARGE, 0.5, 0.4),
            ('Хочешь сыграть?', COLOR_WHITE, FONT_LARGE, 0.5, 0.6)
        ],
        'buttons': [
            ('Выйти', 'end_game', 0.35, 0.8),
            ('Давай!', 'RulesPage', 0.65, 0.8)
        ]
    },
    'RulesPage': {
        'labels': [
            ('Задай мне любой вопрос...', COLOR_WHITE, FONT_LARGE, 0.5, 0.2),
            ('О прошлом, о будущем, о настоящем...', COLOR_LIME, FONT_LARGE, 0.5, 0.4),
            ('И получи свой судьбоносный ответ', COLOR_WHITE, FONT_LARGE, 0.5, 0.6)
        ],
        'buttons': [
            ('Отлично', 'create_game', 0.5, 0.8)
        ]
    }
}

GAME_PAGE_DATA = {
    'labels': [
        ('Введи свой вопрос...', COLOR_LIME, FONT_MEDIUM, 0.5, 0.15),
        ('...и нажми на шар...', COLOR_WHITE, FONT_MEDIUM, 0.5, 0.4),

    ]
}

FINAL_PAGE_DATA = {
        'buttons': [
            ('Выйти', 'end_game', 0.35, 0.6),
            ('Давай!', 'create_game', 0.65, 0.6)
        ]
}

ERROR_MESSAGES = {
    'empty': 'В поле пусто',
    'too_short': 'Слишком мало символов',
    'not_alpha': 'А как же буковки?',
    'not_question': 'Шару нужен знак вопроса в конце'
}

GAME_MESSAGES = {
    'waiting': [
        'Жду ответа от Вселенной...', 'Посылаю запрос в космос...',
        'Звёзды просят немного подождать...', 'Дай-ка подумать...',
        'Получаю твой ответ...'
    ],
    'loading': [
        'Генерирую цикл...',
        'Создаю всё с нуля...',
        'Очищаю всё лишнее...',
        'Отлично! Начинаем...',
        'Дай мне пару секундочек!'
    ],
    'farewell': [
        'До новых встреч!',
        'Заглядывай ко мне ещё!',
        'Был рад поработать с тобой!',
        'Ты это, заходи, если что...',
        'Надеюсь, еще увидимся!'
    ],
    'answers': [
        'Бесспорно', 'Предрешено', 'Никаких сомнений',
        'Определённо да', 'Можешь быть уверен в этом',
        'Мне кажется - да', 'Вероятнее всего',
        'Хорошие перспективы', 'Знаки говорят - да', 'Да',
        'Пока неясно, попробуй снова', 'Спроси позже',
        'Лучше не рассказывать', 'Сейчас нельзя предсказать',
        'Сконцентрируйся и спроси опять', 'Даже не думай',
        'Мой ответ - нет', 'По моим данным - нет',
        'Перспективы не очень хорошие', 'Весьма сомнительно'
    ]
}

COLORS = [
    '#99ff66', '#ff1493', '#00ffff', '#ffe119', '#3cb44b', '#f58231', '#f032e6', '#bcf60c',
    '#fabebe', '#e6beff', '#fffac8', '#aaffc3', '#ffd8b1', '#ff00ff', '#00ff7f', '#1e90ff',
    '#ff8c00', '#ba55d3', '#adff2f', '#ff6347', '#40e0d0', '#7b68ee', '#00fa9a', '#ff4500',
    '#12cbc4', '#fda7df', '#ed4c67', '#a3cb38', '#2ed573', '#ff4757', '#ffa502', '#7efff5',
    '#fffa65', '#ffaf40', '#ff1e56', '#ffacb7', '#baffc9', '#ffb3ff', '#85e3ff', '#9797ff',
    '#e1ffb1', '#ffd3b6', '#ff8b94', '#ffaaa5', '#a8e6cf', '#dcedc1', '#ffd3b6', '#ff8b94',
    '#00ffcc', '#ccff00'
]