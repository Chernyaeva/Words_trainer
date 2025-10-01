import kivy.core.window.window_sdl2
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import random
from kivy.storage.jsonstore import JsonStore
from kivy.utils import platform
from kivy.config import Config
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView
from kivy.app import runTouchApp
from kivy.properties import ObjectProperty
from kivy.storage.jsonstore import JsonStore
# import gspread
# from dict_update import update_dict_1_level, update_dict_3_levels


verbs_store = JsonStore('verbs.json')
adverbs_store = JsonStore('adverbs.json')
nouns_store = JsonStore('nouns.json')
adjectives_store = JsonStore('adjectives.json')
verbs_with_prepositions_store = JsonStore('verbs_with_prepositions.json')

# sa = gspread.service_account(filename="service_account.json")
# sh = sa.open("Deutsch")


Config.set('graphics', 'resizable', True)                   # now we can use own pictures for buttons


max_mst_qnt = 5
""" 
Variable max_mst_qnt defines when a word is not learned and repeats.
"""
trial_qnt = 1                                            # variable defines possible quantity of trials to input a word
scores_str_qnt = 25


class LearnScreen(BoxLayout):
    """ The MyVerbsScreen object contains structure of program's interface and all the steps of user's session """
    _screen_manager = ObjectProperty(None)

    def __init__(self, **kwargs):
        """
        __init__ Function:

        - depending on device defines sizes of boxes and fonts
        - defines quantity of trials to input verb as 0
        - defines list of learned verbs as empty list
        - draws button to begin
        """
        super(LearnScreen, self).__init__(**kwargs)
        Window.bind(on_keyboard=self.back_click)
        self.orientation = "vertical"
        self.my_anch_for_russ = AnchorLayout(anchor_x='center', anchor_y='top', size_hint=(1, 0.2))
        if platform == 'android':
            self.russ_font_size = self.my_anch_for_russ.width
            self.common_font_size = self.my_anch_for_russ.width / 1.5
            self.input_font_size = self.my_anch_for_russ.width / 1.5
            self.empty_label_big = Label(
                                         size_hint=(1, 0.5)
                                         )
            self.mistake_text = "Den größten Fehler,\nden man im Leben machen kann,\nist, immer Angst zu haben,\neinen Fehler zu machen.\n(Dietrich Bonhoeffer)"
        else:
            self.russ_font_size = 50
            self.common_font_size = 30
            self.input_font_size = 17
            self.empty_label_big = Label(
                                         size_hint=(1, 0.2)
                                         )
            self.mistake_text = "Den größten Fehler, den man im Leben machen kann,\nist, immer Angst zu haben, einen Fehler zu machen.\n(Dietrich Bonhoeffer)"

        self.InsideLayout = BoxLayout(orientation='vertical', size_hint = [1, 2])

        MyVerbsBeginButton = Button(text="Verben lernen",
                                    background_color=(0 / 255.0, 191 / 255.0, 255 / 255.0, 1),
                                    on_press=self.verbs_begin,
                                    font_size=self.common_font_size)
        MyNounsBeginButton = Button(text="Nomen lernen",
                                    background_color=(116 / 255.0, 141 / 255.0, 242 / 255.0, 1),
                                    on_press=self.nouns_begin,
                                    font_size=self.common_font_size)
        MyAdjectivesBeginButton = Button(text="Adjektive lernen",
                                    background_color=(77 / 255.0, 228 / 255.0, 255 / 255.0, 1),
                                    on_press=self.adjectives_begin,
                                    font_size=self.common_font_size)
        MyAdverbsBeginButton = Button(text="Adverbien lernen",
                                    background_color=(255 / 255.0, 255 / 255.0, 0 / 255.0, 1),
                                    on_press=self.adverbs_begin,
                                    font_size=self.common_font_size)
        MyvVerbsWithPrepositionsBeginButton = Button(text="Verb + Fall + Präp. lernen",
                                    background_color=(250 / 255.0, 185 / 255.0, 7 / 255.0, 1),
                                    on_press=self.verbs_with_prepositions_begin,
                                    font_size=self.common_font_size)
        ExitButton = Button(text="Schließen",
                            background_color=(255 / 255.0, 98 / 255.0, 97 / 255.0, 1),
                            on_press=self.exit_app,
                            font_size=self.common_font_size)
        UpdateButton = Button(text="Aktualisieren",
                                 background_color=(60 / 255.0, 220 / 255.0,78 / 255.0, 1),
                                 on_press=self.update,
                                 font_size=self.common_font_size)
        self.InsideLayout.add_widget(MyNounsBeginButton)
        self.InsideLayout.add_widget(MyVerbsBeginButton)
        self.InsideLayout.add_widget(MyAdjectivesBeginButton)
        self.InsideLayout.add_widget(MyAdverbsBeginButton)
        self.InsideLayout.add_widget(MyvVerbsWithPrepositionsBeginButton)
        self.InsideLayout.add_widget(ExitButton)
        self.InsideLayout.add_widget(Label())
        self.InsideLayout.add_widget(UpdateButton)
        self.add_widget(Label())
        self.add_widget(self.InsideLayout)
        self.add_widget(Label())
        self.cur_mst_qnt = 0
        self.MenuScoreBox = BoxLayout(size_hint=(1, 0.1))
        self.MenuScoreBox.add_widget(Label())
        self.ScoreButton = Button(text="Score",
                                            on_press=self.score,
                                            font_size=self.common_font_size)
        self.MenuButton = Button(text="Hauptmenü",
                                 on_press=self.main_menu,
                                 font_size=self.common_font_size)
        self.BackBox = BoxLayout(orientation='vertical',
                                 size_hint=(0.6, 1))
        self.BackButton = Button(text="Zurück",
                                 on_press=self.back_button,
                                 font_size=self.common_font_size)

        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(Label())
        self.BackBox.add_widget(self.BackButton)
        self.MenuScoreBox.add_widget(self.ScoreButton)
        self.MenuScoreBox.add_widget(self.MenuButton)

        self.ForScore = BoxLayout(size_hint=(1, 0.1))
        self.ScoreWidget = GridLayout(cols=1, spacing=10, size_hint_y=None)
        self.ScoreWidget.bind(minimum_height=self.ScoreWidget.setter('height'))
        root = ScrollView(size_hint=(1, None), size=(Window.width, Window.height))
        root.add_widget(self.ScoreWidget)
        self.ForScore.add_widget(self.BackBox)
        self.ForScore.add_widget(root)
        self.screen = 1
        self.something_false_flag = 0

    def back_button(self, *args):
        if self.screen == 1:
            self.exit_app()
        elif self.screen == 2:
            if self.learning_obj == 1 or self.learning_obj == 2 or self.learning_obj == 5:
                if self.level == 1:
                    self.build_level_1()
                elif self.level == 2:
                    self.build_level_2()
                elif self.level == 3:
                    self.build_level_3()
                elif self.level == 4:
                    self.build_done_all_levels()
            elif self.learning_obj == 3 or self.learning_obj == 4:
                if self.level == 4:
                    self.build_done_the_only_word()
                else:
                    self.build_the_only_screen()
        elif self.screen == 3:
            self.main_menu()


    def back_click(self, window, key, *args):
        if key == 27:
            self.back_button()
            return True
        else:
            return True


    def exit_app(self, *args):
        App.get_running_app().stop()
        Window.close()

    def main_menu(self, *args):
        self.clear_widgets()
        self.orientation = "vertical"
        self.add_widget(Label())
        self.add_widget(self.InsideLayout)
        self.add_widget(Label())
        self.screen = 1

    def score(self, *args):
        self.cur_score_text = ""
        self.score_label = Label(text="")
        self.clear_widgets()
        self.ScoreWidget.clear_widgets()
        if self.learning_obj == 1:
            score_storage = nouns_store
        elif self.learning_obj == 2:
            score_storage = verbs_store
        elif self.learning_obj == 3:
            score_storage = adjectives_store
        elif self.learning_obj == 4:
            score_storage = adverbs_store
        elif self.learning_obj == 5:
            score_storage = verbs_with_prepositions_store
        for key in score_storage.keys():
            self.cur_score_text = f'{key} - {score_storage.get(key)["mst_qnt"]}\n'
            self.score_label = Label(text=self.cur_score_text, size_hint_y=None, height=40)
            self.ScoreWidget.add_widget(self.score_label)
        self.add_widget(self.ForScore)
        self.screen = 2

    def update(self, *args):
        """ This function is supposed to update dictionaries from google sheets"""
        # update_dict_3_levels(sh.worksheet("Verben"), verbs_store)
        # update_dict_3_levels(sh.worksheet("Nomen"), nouns_store)
        # update_dict_3_levels(sh.worksheet("Verben_Praepositionen"), verbs_with_prepositions_store)
        # update_dict_1_level(sh.worksheet("Adverbs"), adverbs_store)
        # update_dict_1_level(sh.worksheet("Adjektive"), adjectives_store)

    def focus_input(self, *args):
        """ This function returns the cursor to the input window """
        self.my_user_input.focused = True

    def input_white(self):
        """ This function makes input window white after it was pink due to user error """
        self.my_user_input.background_color = (1, 1, 1, 1)


    def find_word(self, *args):
        """ This function returns a new word from store of words to ensure a new word for user """
        if self.learning_obj == 1:
            self.store = nouns_store
        elif self.learning_obj == 2:
            self.store = verbs_store
        elif self.learning_obj == 3:
            self.store = adjectives_store
        elif self.learning_obj == 4:
            self.store = adverbs_store
        elif self.learning_obj == 5:
            self.store = verbs_with_prepositions_store
        while True:
            key = random.choice(self.store.keys())
            dice = random.randint(0, 9)
            limit = self.store[key]['mst_qnt']
            if dice < limit:
                return key

    def build_the_only_screen(self, *args):
        """
        Function for building of the only level of user's session of learning words

        - draws boxes for russian translation of an word and user input

        """
        self.key = self.find_word()
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.clear_widgets()
        self.my_anch_for_russ = AnchorLayout(anchor_x='center', anchor_y='top', size_hint=(1, 0.2))
        self.russian = Label(text=self.key, font_size=self.russ_font_size, bold=True, valign='middle')
        self.my_anch_for_russ.add_widget(self.russian)
        self.the_only_word_box = BoxLayout(size_hint=(1, 0.9),
                                    orientation="vertical")
        self.my_little_box = BoxLayout(orientation="vertical", size_hint=(1, 1))
        self.my_user_input = TextInput(font_size=self.input_font_size*2,
                                       multiline=False)
        self.my_user_input.bind(on_text_validate=self.submit_the_only_word)
        self.my_little_box.add_widget(Label())
        self.my_little_box.add_widget(self.my_user_input)
        self.submit_btn = Button(text="prüfen",
                                 font_size=self.common_font_size/1.5,
                                 background_color=(0, 1, 10, 0.8),
                                 on_press=self.submit_the_only_word,
                                 on_touch_up=self.focus_input
                                 )
        self.my_little_box.add_widget(self.submit_btn)
        self.add_widget(self.my_anch_for_russ)
        self.the_only_word_box.add_widget(self.my_little_box)
        self.the_only_word_box.add_widget(Label())
        self.the_only_word_box.add_widget(Label())
        self.add_widget(self.the_only_word_box)
        self.add_widget(self.MenuScoreBox)
        self.screen = 3
        self.level = 1


    def build_done_the_only_word(self, *args):
        """
        Function builds screen with the right translation of a word
        """
        self.the_only_word_box.clear_widgets()
        self.the_only_word_box.add_widget(Label(text=self.store.get(self.key)['word'],
                              color=(0, 9, 0, 1),
                              font_size=self.common_font_size*2,
                              italic=True))
        self.screen = 4


    def build_level_1(self, *args):
        """
        Function for building of first level of user's session of learning words

        - defines session's level as 1
        - draws boxes for verb in different tenses or boxes for noun, article and plural or other relevant
        subjects for different words
        - draws input window and button to check
        """
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.level = 1
        if self.learning_obj == 1:
            f1_name = "Substantiv"
            f2_name = "Artikel"
            f3_name = "Plural"
        elif self.learning_obj == 2:
            f1_name = "Infinitiv"
            f2_name = "Präteritum"
            f3_name = "Perfekt"
        elif self.learning_obj == 5:
            f1_name = "Verb"
            f2_name = "Präposition"
            f3_name = "Fall (N/F/D/Akk)"
        self.clear_widgets()
        self.my_anch_for_russ = AnchorLayout(anchor_x='center', anchor_y='top', size_hint=(1, 0.2))
        self.russian = Label(text=self.key, font_size=self.russ_font_size, bold=True, valign='middle')
        self.my_anch_for_russ.add_widget(self.russian)
        self.my_grid = GridLayout(cols=2, size_hint=(1, 0.5), spacing=20)
        self.my_little_box = BoxLayout(orientation="vertical", size_hint=(1, 1))
        self.f1 = Label(text=f1_name, font_size=self.common_font_size, size_hint=(1, 1))
        self.my_user_input = TextInput(font_size=self.input_font_size,
                                       multiline=False)
        self.my_user_input.bind(on_text_validate=self.submit_word_many_levels)
        self.f2 = Label(text=f2_name,
                        font_size=self.common_font_size,
                        size_hint=(1, 1))
        self.f3 = Label(text=f3_name, font_size=self.common_font_size, size_hint=(1, 1))
        self.my_grid.add_widget(self.f1)
        self.my_little_box.add_widget(Label())
        self.my_little_box.add_widget(self.my_user_input)
        self.submit_btn = Button(text="prüfen",
                                 font_size=self.common_font_size/1.5,
                                 background_color=(0, 1, 10, 0.8),
                                 on_press=self.submit_word_many_levels,
                                 on_touch_up=self.focus_input
                                 )
        self.my_little_box.add_widget(self.submit_btn)
        self.my_grid.add_widget(self.my_little_box)
        self.my_grid.add_widget(self.f2)
        self.my_grid.add_widget(Label(size_hint=(1, 0.4)))
        self.my_grid.add_widget(self.f3)
        self.add_widget(self.my_anch_for_russ)
        self.add_widget(self.my_grid)
        self.add_widget(self.empty_label_big)
        self.add_widget(self.MenuScoreBox)
        self.screen = 3


    def build_level_2(self, *args):
        """
        Function for building of second level of user's session of learning words

        - defines session's level as 2
        - using boxes from previous level builds screen to learn relativ subject
        - draws box with previous relative subject of word written correctly
        """
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.level = 2
        self.clear_widgets()
        self.my_grid.clear_widgets()
        self.my_user_input.text = ""
        self.my_grid.add_widget(self.f2)
        self.my_grid.add_widget(self.my_little_box)
        self.my_grid.add_widget(self.f3)
        self.my_grid.add_widget(Label(size_hint=(1, 0.4)))
        self.my_grid.add_widget(self.f1)
        self.f1_right = Label(text=self.store.get(self.key)['f1'],
                              color=(0, 9, 0, 1),
                              font_size=self.common_font_size,
                              italic=True)
        self.my_grid.add_widget(self.f1_right)
        self.add_widget(self.my_anch_for_russ)
        self.add_widget(self.my_grid)
        self.add_widget(self.empty_label_big)
        self.add_widget(self.MenuScoreBox)
        self.screen = 3

    def build_level_3(self, *args):
        """
        Function for building of third level of user's session of learning verbs

        - defines session's level as 3
        - using boxes from previous levels builds screen to learn third form of verb
        - draws box with previous form of verb written correctly
        """
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.level = 3
        self.clear_widgets()
        self.my_grid.clear_widgets()
        self.my_user_input.text = ""
        self.my_grid.add_widget(self.f3)
        self.my_grid.add_widget(self.my_little_box)
        self.my_grid.add_widget(self.f1)
        self.my_grid.add_widget(self.f1_right)
        self.my_grid.add_widget(self.f2)
        self.f2_right = Label(text=self.store.get(self.key)['f2'],
                              color=(0, 9, 0, 1),
                              font_size=self.common_font_size,
                              italic=True)
        self.my_grid.add_widget(self.f2_right)
        self.add_widget(self.my_anch_for_russ)
        self.add_widget(self.my_grid)
        self.add_widget(self.empty_label_big)
        self.add_widget(self.MenuScoreBox)
        self.screen = 3

    def build_done_all_levels(self, *args):
        """
        Function to show the word with alls the relative subjects if user didn't input it.
        """
        self.my_grid.clear_widgets()
        self.my_grid.add_widget(self.f1)
        self.my_grid.add_widget(self.f1_right)
        self.my_grid.add_widget(self.f2)
        self.my_grid.add_widget(self.f2_right)
        self.my_grid.add_widget(self.f3)
        self.f3_right = Label(text=self.store.get(self.key)['f3'],
                              color=(0, 9, 0, 1),
                              font_size=self.common_font_size,
                              italic=True)
        self.my_grid.add_widget(self.f3_right)
        self.screen = 4

    def mistake_screen(self, *args):
        """ This function gives user an inspiring message: picture and quote. Picture is a button to continue. """
        self.clear_widgets()
        self.add_widget(Label(text=self.mistake_text,
                              valign='middle',
                              size_hint=[1,0.2],
                              font_size=self.common_font_size))
        if self.learning_obj == 1:
            self.add_widget(Button(background_normal='nails.png',
                               on_press=self.nouns_begin))
        elif self.learning_obj == 2:
            self.add_widget(Button(background_normal='nails.png',
                               on_press=self.verbs_begin))
        elif self.learning_obj == 3:
            self.add_widget(Button(background_normal='nails.png',
                               on_press=self.adjectives_begin))
        elif self.learning_obj == 4:
            self.add_widget(Button(background_normal='nails.png',
                               on_press=self.adverbs_begin))
        elif self.learning_obj == 5:
            self.add_widget(Button(background_normal='nails.png',
                               on_press=self.verbs_with_prepositions_begin))
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.screen == 5

    def adjectives_begin(self, *args):
        """
        Beginning function for learning adjectives

        - check if user learned all the adjectives or not
        - calls end function or define new adjectives and calls function for building of adjectives screen
        """
        self.something_false_flag = 0
        self.learning_obj = 3
        self.cur_mst_qnt = 0
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.build_the_only_screen()

    def adverbs_begin(self, *args):
        """
        Beginning function for learning adverbs
        - calls end function or define new adverbs and calls function for building of adverbs screen
        """
        self.something_false_flag = 0
        self.learning_obj = 4
        self.cur_mst_qnt = 0
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.build_the_only_screen()


    def nouns_begin(self, *args):
        """
        Beginning function for learning nouns

        - check if user learned all the nouns or not
        - calls end function or define new noun and calls function for building of first level
        and function for focused input
        """
        self.something_false_flag = 0
        self.learning_obj = 1
        self.cur_mst_qnt = 0
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.key = self.find_word()
        self.build_level_1()

    def verbs_begin(self, *args):
        """
        Beginning function for learning verbs

        - check if user learned all the verbs or not
        - calls end function or define new verb and calls function for building of first level
        and function for focused input
        """
        self.something_false_flag = 0
        self.learning_obj = 2
        self.cur_mst_qnt = 0
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.key = self.find_word()
        self.build_level_1()

    def verbs_with_prepositions_begin(self, *args):
        """
        Beginning function for learning verbs with prepositions

        - calls end function or define new verb and calls function for building of first level
        and function for focused input
        """
        self.something_false_flag = 0
        self.learning_obj = 5
        self.cur_mst_qnt = 0
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        self.key = self.find_word()
        self.build_level_1()


    def submit_the_only_word(self, *args):
        """
        Function to check user's input for words woth only 1 screen or level

        - if input is correct - calls functions to find and schow new word
        - if input is not correct - depending on quantity of trials to input gives user  another chance or calls
        function to show right answer and calls beginning function.
        - if quantity of trials will be reached and user doesn't enter right form -
        word's mistakes quantity will be increased in store, so depending on this parameter word will be shown more
        often or not.
        """
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        if self.my_user_input.text.lower() == self.store.get(self.key)['word']:
            self.cur_mst_qnt = 0
            if self.store.get(self.key)['mst_qnt'] > 0:
                if self.something_false_flag == 0:
                    self.store[self.key]['mst_qnt'] -= 1
                    self.store[self.key] = self.store[self.key]

            if self.learning_obj==3:
                self.adjectives_begin()
            elif self.learning_obj==4:
                self.adverbs_begin()
        else:
            if self.cur_mst_qnt > trial_qnt:
                self.store[self.key]['mst_qnt'] += 1
                self.store[self.key] = self.store[self.key]
                self.something_false_flag = 1
                self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                Clock.schedule_once(lambda dt: self.input_white(), 0.2)
                Clock.schedule_once(lambda dt: self.focus_input(), 0.2)
                Clock.schedule_once(lambda dt: self.build_done_the_only_word(), 0.2)
                self.cur_mst_qnt = 0
                Clock.schedule_once(lambda dt: self.mistake_screen(), 3)
            else:
                self.cur_mst_qnt += 1
                self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                Clock.schedule_once(lambda dt: self.input_white(), 0.2)


    def submit_word_many_levels(self, *args):
        """
        Function to check user's input for words with 3 screen levels

        - checks level of user's session
        - depending on level checks trial
        - if input is correct - calls function to build next level screen or beginning function
        - if input is not correct - depending on quantity of trials to input calls function
        to build next level screen or show the correct content and calls beginning function.
        - if quantity of trials will be reached and user doesn't enter right word -
        word's mistakes quantity will be increased in store, so depending on this parameter verb will be shown more
        often or not
        """
        Clock.schedule_once(lambda dt: self.focus_input(), 0.1)
        if self.level == 1:
            if self.my_user_input.text.lower() == self.store.get(self.key)['f1'].lower():
                self.cur_mst_qnt = 0
                self.build_level_2()
            else:
                if self.cur_mst_qnt > trial_qnt:
                    self.store[self.key]['mst_qnt'] += 1
                    self.store[self.key] = self.store[self.key]
                    self.cur_mst_qnt = 0
                    self.something_false_flag = 1
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)
                    Clock.schedule_once(lambda dt: self.focus_input(), 0.2)
                    self.build_level_2()
                else:
                    self.cur_mst_qnt += 1
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)
        elif self.level == 2:
            if self.my_user_input.text.lower() == self.store.get(self.key)['f2'].lower():
                self.cur_mst_qnt = 0
                self.build_level_3()
            else:
                if self.cur_mst_qnt > trial_qnt:
                    self.store[self.key]['mst_qnt'] += 1
                    self.store[self.key] = self.store[self.key]
                    self.cur_mst_qnt = 0
                    self.something_false_flag = 1
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)
                    Clock.schedule_once(lambda dt: self.focus_input(), 0.2)
                    self.build_level_3()
                else:
                    self.cur_mst_qnt += 1
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)
        elif self.level == 3:
            if self.my_user_input.text.lower() == self.store.get(self.key)['f3'].lower():
                self.cur_mst_qnt = 0
                if self.store.get(self.key)['mst_qnt'] > 0:
                    if self.something_false_flag == 0:
                        self.store[self.key]['mst_qnt'] -= 1
                        self.store[self.key] = self.store[self.key]

                if self.learning_obj == 1:
                    self.nouns_begin()
                elif self.learning_obj == 2:
                    self.verbs_begin()
                elif self.learning_obj == 5:
                    self.verbs_with_prepositions_begin()
            else:
                if self.cur_mst_qnt > trial_qnt:
                    self.store[self.key]['mst_qnt'] += 1
                    self.store[self.key] = self.store[self.key]
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)
                    Clock.schedule_once(lambda dt: self.focus_input(), 0.2)
                    Clock.schedule_once(lambda dt: self.build_done_all_levels(), 0.2)
                    self.cur_mst_qnt = 0
                    Clock.schedule_once(lambda dt: self.mistake_screen(), 3)
                else:
                    self.cur_mst_qnt += 1
                    self.my_user_input.background_color = (0.8, 0.5, 0.5, 1.0)
                    Clock.schedule_once(lambda dt: self.input_white(), 0.2)



class MyApp(App):

    def build(self):
        return LearnScreen()


if __name__ == '__main__':
    MyApp().run()                                       # run our app
