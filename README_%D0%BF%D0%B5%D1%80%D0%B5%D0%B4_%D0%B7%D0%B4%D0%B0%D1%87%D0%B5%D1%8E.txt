Практична робота 1 — Основи прикладної геостатистики

Файли:
- pr1_5.ipynb — Jupyter Notebook із заповненими відповідями.
- task2_sd.py — окремий Python-скрипт для обчислення SD.
- Геостат1.docx — документ із відповідями.

ВАЖЛИВО: у наданому наборі файлів НЕ було:
- faithful.csv
- point_distance.csv
- папки tests/ з файлами q1_2.py, q1_4.py, q1_5.py, q2_3.py, q2_4.py

Notebook звертається до цих CSV і тестів. Без них повний запуск Run All та перевірка автогрейдером не завершаться успішно.
Ці файли потрібно отримати з матеріалів курсу / початкового архіву практичної роботи; дані не створювалися штучно.

Середовище:
- Python 3
- jupyter
- numpy
- matplotlib
- datascience
- gofer-grader (для from gofer.ok import check та grade_notebook)

Після додавання відсутніх CSV і папки tests:
1. Відкрити pr1_5.ipynb у Jupyter.
2. Вибрати Kernel -> Restart & Run All (або Run All).
3. Переконатися, що немає помилок.
4. File -> Save and Checkpoint.

GitHub:
Створити власний репозиторій і завантажити до нього ці файли разом із faithful.csv, point_distance.csv та папкою tests/.
Після створення репозиторію вставити його URL у рядок «Посилання на Git-репозиторій» у Геостат1.docx.

Перевірені значення окремого скрипта:
average = 39.5
variance = 434.5
population SD = 20.844...
