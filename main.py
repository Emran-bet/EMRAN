










from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image as KivyImage
from kivy.uix.scrollview import ScrollView
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
from kivy.core.text import LabelBase

import arabic_reshaper
from bidi.algorithm import get_display
import webbrowser
import os

BASE_DIR = os.path.dirname(__file__)
FONT = os.path.join(BASE_DIR, "assets", "NotoNaskhArabic-Regular.ttf")

LabelBase.register(name="Persian", fn_regular=FONT)

def fa(text):
    return "\n".join(
        get_display(arabic_reshaper.reshape(line))
        for line in text.split("\n")
    )

Window.clearcolor = get_color_from_hex("#09090B")

RED = get_color_from_hex("#A30D1B")
WHITE = get_color_from_hex("#F2F0F0")
MUTED = get_color_from_hex("#B8AEB0")


class EmranApp(App):
    title = "EMRAN"

    def build(self):
        page = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10)
        )

        scroll = ScrollView()

        content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(11),
            padding=[0, dp(8), 0, dp(18)]
        )

        content.bind(minimum_height=content.setter("height"))

        logo = os.path.join(BASE_DIR, "assets", "icon.png")

        if os.path.exists(logo):
            content.add_widget(
                KivyImage(
                    source=logo,
                    size_hint_y=None,
                    height=dp(220),
                    allow_stretch=True,
                    keep_ratio=True
                )
            )

        content.add_widget(
            Label(
                text="[b]EMRAN[/b]",
                markup=True,
                font_size="30sp",
                color=WHITE,
                size_hint_y=None,
                height=dp(48)
            )
        )

        content.add_widget(
            Label(
                text=fa("دستیار راهنمای بازیابی حساب واتساپ"),
                font_name="Persian",
                font_size="15sp",
                color=MUTED,
                size_hint_y=None,
                height=dp(40)
            )
        )

        intro = Label(
            text=fa(
                "برند اختصاصی EMRAN\n"
                "این برنامه برای بررسی مشکلات ورود و راهنمایی "
                "استفاده از مسیرهای رسمی پشتیبانی است.\n"
                "محدودیت‌های سرور واتساپ را دور نمی‌زند."
            ),
            font_name="Persian",
            font_size="14sp",
            color=WHITE,
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(125)
        )

        intro.bind(size=lambda w, s: setattr(w, "text_size", s))
        content.add_widget(intro)

        self.status = Label(
            text=fa("یک گزینه را انتخاب کن."),
            font_name="Persian",
            font_size="14sp",
            color=RED,
            size_hint_y=None,
            height=dp(75),
            halign="center",
            valign="middle"
        )

        self.status.bind(
            size=lambda w, s: setattr(w, "text_size", s)
        )

        content.add_widget(self.status)

        self.add_action(
            content, "راهنمای خطای امنیتی", self.security_help
        )

        self.add_action(
            content, "راهنمای حساب مسدودشده", self.ban_help
        )

        self.add_action(
            content, "بررسی اتصال اینترنت", self.network_help
        )

        self.add_action(
            content, "پشتیبانی رسمی واتساپ", self.open_support
        )

        self.add_action(
            content, "مرکز راهنمای واتساپ", self.open_help
        )

        content.add_widget(
            Label(
                text=fa("ساخته‌شده با برند EMRAN • نسخه 1.0"),
                font_name="Persian",
                font_size="12sp",
                color=MUTED,
                size_hint_y=None,
                height=dp(48)
            )
        )

        scroll.add_widget(content)
        page.add_widget(scroll)

        return page

    def add_action(self, parent, caption, callback):
        btn = Button(
            text=fa(caption),
            size_hint_y=None,
            height=dp(52),
            background_normal="",
            background_color=RED,
            color=(1, 1, 1, 1),
            font_name="Persian",
            font_size="15sp"
        )

        btn.bind(on_release=lambda *_: callback())
        parent.add_widget(btn)

    def security_help(self):
        self.status.text = fa(
            "نسخه رسمی واتساپ را به‌روز کن، تاریخ و ساعت گوشی "
            "را خودکار بگذار و اتصال اینترنت پایدار را امتحان کن."
        )

    def ban_help(self):
        self.status.text = fa(
            "اگر گزینه درخواست بررسی در برنامه وجود دارد، "
            "از همان مسیر استفاده کن؛ در غیر این صورت با "
            "پشتیبانی رسمی تماس بگیر."
        )

    def network_help(self):
        self.status.text = fa(
            "وای‌فای و داده موبایل را جداگانه آزمایش کن؛ "
            "حالت پرواز را خاموش کن و تاریخ و ساعت را بررسی کن."
        )

    def open_support(self):
        webbrowser.open("https://www.whatsapp.com/contact/")

    def open_help(self):
        webbrowser.open("https://faq.whatsapp.com/")


if __name__ == "__main__":
    EmranApp().run()
