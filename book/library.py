import os
import json

from kivy.metrics import dp
from kivy.utils import get_color_from_hex
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.text import LabelBase

BASE = os.path.dirname(os.path.dirname(__file__))
FONT = os.path.join(BASE, "assets", "NotoNaskhArabic-Regular.ttf")
DATA = os.path.join(BASE, "book", "content.json")

LabelBase.register(name="Persian", fn_regular=FONT)

GOLD = get_color_from_hex("#D6AE58")
WHITE = get_color_from_hex("#F5F1E8")
MUTED = get_color_from_hex("#AAA29A")
BLACK = get_color_from_hex("#090909")


def fa(text):
    import arabic_reshaper
    from bidi.algorithm import get_display
    return "\n".join(
        get_display(arabic_reshaper.reshape(line))
        for line in text.split("\n")
    )


class LibraryScreen(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12),
            **kwargs
        )

        self.data = self.load_book()

        self.status = Label(
            text=fa("کتابخانه هوشمند EMRAN"),
            font_name="Persian",
            font_size="16sp",
            color=GOLD,
            size_hint_y=None,
            height=dp(45)
        )
        self.add_widget(self.status)

        self.title = Label(
            text="[b]EMRAN[/b]",
            markup=True,
            font_size="32sp",
            color=GOLD,
            size_hint_y=None,
            height=dp(55)
        )
        self.add_widget(self.title)

        self.book_title = Label(
            text=fa(self.data.get("title", "روباه‌تر از روباه")),
            font_name="Persian",
            font_size="21sp",
            color=WHITE,
            size_hint_y=None,
            height=dp(65)
        )
        self.add_widget(self.book_title)

        self.info = Label(
            text=fa("مطالعه آفلاین | نسخه اختصاصی"),
            font_name="Persian",
            font_size="13sp",
            color=MUTED,
            size_hint_y=None,
            height=dp(35)
        )
        self.add_widget(self.info)

        self.scroll = ScrollView()

        self.chapter_box = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            size_hint_y=None
        )
        self.chapter_box.bind(
            minimum_height=self.chapter_box.setter("height")
        )

        self.scroll.add_widget(self.chapter_box)
        self.add_widget(self.scroll)

        self.show_chapters()

    def load_book(self):
        try:
            with open(DATA, "r", encoding="utf-8") as file:
                return json.load(file)
        except Exception:
            return {
                "title": "روباه‌تر از روباه",
                "chapters": []
            }

    def show_chapters(self):
        self.chapter_box.clear_widgets()

        chapters = self.data.get("chapters", [])

        if not chapters:
            label = Label(
                text=fa(
                    "هنوز فصلی اضافه نشده است.\n"
                    "پس از تأیید نسخه کتاب، مطالب وارد می‌شوند."
                ),
                font_name="Persian",
                font_size="15sp",
                color=WHITE,
                halign="center",
                size_hint_y=None,
                height=dp(130)
            )
            self.chapter_box.add_widget(label)
            return

        for index, chapter in enumerate(chapters):
            btn = Button(
                text=fa(chapter.get("title", f"فصل {index + 1}")),
                font_name="Persian",
                font_size="16sp",
                color=BLACK,
                background_normal="",
                background_color=GOLD,
                size_hint_y=None,
                height=dp(55)
            )
            btn.bind(
                on_release=lambda instance, item=chapter:
                self.open_chapter(item)
            )
            self.chapter_box.add_widget(btn)

    def open_chapter(self, chapter):
        self.chapter_box.clear_widgets()

        back = Button(
            text=fa("بازگشت به فصل‌ها"),
            font_name="Persian",
            background_normal="",
            background_color=GOLD,
            color=BLACK,
            size_hint_y=None,
            height=dp(50)
        )
        back.bind(on_release=lambda *_: self.show_chapters())
        self.chapter_box.add_widget(back)

        title = Label(
            text=fa(chapter.get("title", "")),
            font_name="Persian",
            font_size="20sp",
            color=GOLD,
            size_hint_y=None,
            height=dp(60)
        )
        self.chapter_box.add_widget(title)

        body = Label(
            text=fa(chapter.get("content", "")),
            font_name="Persian",
            font_size="16sp",
            color=WHITE,
            halign="right",
            valign="top",
            size_hint_y=None
        )
        body.bind(
            width=lambda instance, width:
            setattr(instance, "text_size", (width, None))
        )
        body.bind(
            texture_size=lambda instance, size:
            setattr(instance, "height", size[1] + dp(30))
        )
        self.chapter_box.add_widget(body)
