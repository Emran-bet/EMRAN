from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
import webbrowser

Window.clearcolor = get_color_from_hex("#F3F7F4")
GREEN = get_color_from_hex("#087F4F")
DARK = get_color_from_hex("#153A2B")
MUTED = get_color_from_hex("#61736A")

class EmranApp(App):
    title = "EMRAN"

    def build(self):
        page = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(12))
        scroll = ScrollView()
        content = BoxLayout(orientation="vertical", size_hint_y=None,
                            spacing=dp(12), padding=[0, dp(10), 0, dp(18)])
        content.bind(minimum_height=content.setter("height"))

        content.add_widget(Label(text="[b]EMRAN[/b]", markup=True, font_size="34sp",
                                 color=GREEN, size_hint_y=None, height=dp(58)))
        content.add_widget(Label(text="دستیار راهنمای بازیابی حساب واتساپ",
                                 font_size="16sp", color=DARK,
                                 size_hint_y=None, height=dp(38)))

        intro = Label(
            text="محصولی با برند EMRAN\\n"
                 "این برنامه محدودیت‌های سرور واتساپ را دور نمی‌زند؛ "
                 "بلکه برای بررسی مشکل و دسترسی به راه‌های رسمی پشتیبانی کمک می‌کند.",
            font_size="15sp", color=DARK, halign="center", valign="middle",
            size_hint_y=None, height=dp(118))
        intro.bind(size=lambda w, s: setattr(w, "text_size", s))
        content.add_widget(intro)

        self.status = Label(text="یک گزینه را انتخاب کن.", font_size="14sp",
                            color=GREEN, size_hint_y=None, height=dp(64),
                            halign="center", valign="middle")
        self.status.bind(size=lambda w, s: setattr(w, "text_size", s))
        content.add_widget(self.status)

        self.add_action(content, "راهنمای خطای امنیتی", self.security_help)
        self.add_action(content, "راهنمای حساب مسدودشده", self.ban_help)
        self.add_action(content, "بررسی اتصال اینترنت", self.network_help)
        self.add_action(content, "پشتیبانی رسمی واتساپ", self.open_support)
        self.add_action(content, "مرکز راهنمای واتساپ", self.open_help)

        content.add_widget(Label(
            text="ساخته‌شده با برند EMRAN\\nنسخه 1.0",
            font_size="12sp", color=MUTED, size_hint_y=None, height=dp(55)))
        scroll.add_widget(content)
        page.add_widget(scroll)
        return page

    def add_action(self, parent, caption, callback):
        btn = Button(text=caption, size_hint_y=None, height=dp(54),
                     background_normal="", background_color=GREEN,
                     color=(1, 1, 1, 1), font_size="15sp")
        btn.bind(on_release=lambda *_: callback())
        parent.add_widget(btn)

    def security_help(self):
        self.status.text = ("نسخه رسمی واتساپ را به‌روز کن، تاریخ و ساعت گوشی را خودکار بگذار "
                            "و اتصال اینترنت پایدار را امتحان کن.")

    def ban_help(self):
        self.status.text = ("اگر در صفحه خطا گزینه «درخواست بررسی» وجود دارد، از همان گزینه استفاده کن. "
                            "در غیر این صورت با پشتیبانی رسمی تماس بگیر.")

    def network_help(self):
        self.status.text = ("وای‌فای و داده موبایل را جداگانه آزمایش کن؛ "
                            "حالت پرواز را خاموش کن و تاریخ و ساعت را بررسی کن.")

    def open_support(self):
        webbrowser.open("https://www.whatsapp.com/contact/")

    def open_help(self):
        webbrowser.open("https://faq.whatsapp.com/")

if __name__ == "__main__":
    EmranApp().run()
