#создай приложение для запоминания информацииfrom PyQt5.QtCore import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QButtonGroup, QGroupBox, QPushButton, QRadioButton, QMessageBox, QApplication, QWidget, QHBoxLayout, QLabel, QVBoxLayout
from random import shuffle, randint

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

def show_result():
    RadioGroupBox.hide()
    ansGroupBox.show()
    answer.setText('Следующий вопрос')

def show_question():
    ansGroupBox.hide()
    RadioGroupBox.show()
    answer.setText('Ответить')
    RadioGroup.setExclusive(False)
    rbt_1.setChecked(False)
    rbt_2.setChecked(False)
    rbt_3.setChecked(False)
    rbt_4.setChecked(False)
    RadioGroup.setExclusive(True)

def start_test():
    if answer.text() == 'Ответить':
        check_answer()
    else:
        show_question()

def ask(q:Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    question.setText(q.question)
    lbcorect.setText(q.right_answer)
    show_question()

def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно')
        window.score += 1
    else:
        show_correct('Неверно')
    print('Статистика')
    print('Всего вопроса:', window.total)
    print('Правильных ответов:', window.score)
    print('Рейтинг:', window.score/window.total*100)
    

def show_correct(text):
    lbresalt.setText(text)
    show_result()

def next_question():
    window.total += 1
    cur_question = randint(0, len(questions) - 1)
    ask(questions[cur_question])

def click_ok():
    if answer.text() == 'Ответить':
        check_answer()
    else:
        next_question()

app = QApplication([])
window = QWidget()
 
window.setWindowTitle('Memory Card')
window.resize(400,400)
window.total = 0
window.score = 0

question= QLabel('Какой национальности не существует?')
answer = QPushButton('Ответить')

RadioGroupBox = QGroupBox('Варианты ответов')
rbt_1 = QRadioButton('Энцы')
rbt_2 = QRadioButton('Чулымцы')
rbt_3 = QRadioButton('Смурфы')
rbt_4 = QRadioButton('Алеуты')

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbt_1)
RadioGroup.addButton(rbt_2)
RadioGroup.addButton(rbt_3)
RadioGroup.addButton(rbt_4)



layout1 = QHBoxLayout()
layout2 = QVBoxLayout()
layout3 = QVBoxLayout()

layout2.addWidget(rbt_1)
layout2.addWidget(rbt_2)
layout3.addWidget(rbt_3)
layout3.addWidget(rbt_4)

layout1.addLayout(layout2)
layout1.addLayout(layout3)

RadioGroupBox.setLayout(layout1)
#Создаем панель результатов 
ansGroupBox = QGroupBox('Результат теста')
lbresalt = QLabel('Правильно/Неправильно')
lbcorect = QLabel('Правильный ответ')

layoutres = QVBoxLayout()
layoutres.addWidget(lbresalt,alignment = (Qt.AlignLeft |Qt. AlignTop ))
layoutres.addWidget(lbcorect,alignment = Qt.AlignHCenter, stretch = 2)

ansGroupBox.setLayout(layoutres)

layout4 = QHBoxLayout()
layout4.addWidget(question, alignment = (Qt.AlignHCenter |Qt. AlignVCenter))
layout5 = QHBoxLayout()
layout5.addWidget(RadioGroupBox)
layout5.addWidget(ansGroupBox)

ansGroupBox.hide()

layout6 = QHBoxLayout()
layout6.addStretch(1)
layout6.addWidget(answer, stretch = 2)
layout6.addStretch(1)

mainlayout = QVBoxLayout()
mainlayout.addLayout(layout4, stretch = 2)
mainlayout.addLayout(layout5, stretch = 8)
mainlayout.addStretch(1)
mainlayout.addLayout(layout6, stretch = 1)
mainlayout.addStretch(1)
mainlayout.setSpacing(5)

window.setLayout(mainlayout)

answers = [rbt_1, rbt_2, rbt_3, rbt_4]
questions = []
questions.append(Question('Государственный язык Бразилии', 'Португальский', 'Итальянский', 'Испанский', 'Бразильский'))
questions.append(Question('Национальная хижина якутов', 'Ураса', 'Юрта', 'Иглу', 'Хата'))
questions.append(Question('Какого цвета нет на флаге России?', 'Зелёный', 'Красный', 'Белый', 'Синий'))
questions.append(Question('Сколько народов насчитывается в мире?', '4-5 тыс', '3-4 тыс', '2-3 тыс', '5-6 тыс'))
questions.append(Question('Выберите из предложенного списка одну страну с наибольшей численностью населения.', 'Россия', 'Индия', 'Нигер', 'Ниамей'))
questions.append(Question('Укажите, к какому этносу, согласно географической классификации народов, относятся Белоруссы, Украинцы', 'Славяне', 'Армяне', 'Удмурты', 'Чуваши'))
questions.append(Question('Что является признаком народа?', 'Промышленность', 'язык', 'обычаи', 'традиции'))
questions.append(Question('Назовите крупнейшую языковую семью.', 'Индоевропейская', 'Славянская', 'Тибетская', 'Алтайская'))
questions.append(Question('К какой языковой группе относятся французы, испанцы и португальцы?', 'Французы', 'Ненцы', 'Россияне', 'Озеро Чад'))
questions.append(Question('Какие языки не входят ни в одну языковую группу', 'Корейские', 'Славянская', 'Индоевропейская', 'Индийская'))
questions.append(Question('Какие языки называют реликтовыми?', 'Иллирийский ', 'Российский', 'Английский', 'Чешский'))
questions.append(Question('Назовите, какому народу принадлежит национальный музыкальный инструмент — чатхан.', 'Хакасы', 'Россияне', 'Украинцы', 'Чуваши'))

answer.clicked.connect(click_ok)

next_question()

window.show()
app.exec_()