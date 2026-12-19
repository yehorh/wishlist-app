# WishList · приватний запуск

Python 3.12, один Linux VPS зі сталим локальним диском. Працювати від окремого непривілейованого користувача. Встановити залежності в ізольованому середовищі.

```sh
umask 077
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets;print(secrets.token_hex(32))')"
export CREATE_CODE="$(python -c 'import secrets;print(secrets.token_urlsafe(24))')"
export SITE_HOST=localhost
export LOCAL_HTTP=1
python -m flask --app app init-db
gunicorn --bind 127.0.0.1:8000 --workers 2 'app:create_app()'
```

Локально відкрити http://localhost:8000. Код створення взяти зі змінної CREATE_CODE у приватному терміналі. Не показувати код у кадрі. Для постійного запуску зберегти ключі один раз у захищеному середовищі сервісу поза Git. Повторна генерація SECRET_KEY анулює сесії.

## Перед публікацією

1. Задати SITE_HOST як власне доменне ім’я без схеми та DATABASE як абсолютний шлях на постійному диску, наприклад /var/lib/wishlist/wish.sqlite. Каталог доступний лише користувачу сервісу. Вилучити LOCAL_HTTP. Запустити init-db з цими параметрами.
2. Слухати тільки loopback. На зовнішньому HTTPS-проксі встановити Host власного домену та X-Forwarded-Proto=https, прибирати неперевірені forwarded-заголовки. Перевірити схему HTTPS у гостьовому посиланні, CSRF та Secure cookie. Вимкнути debug, кешування й запис повних URL, cookie та тіла запитів на всіх рівнях. Обмежити частоту POST і розмір запитів.
3. Зберігати захищені резервні копії через SQLite backup API. До оновлення перевірити відновлення копії в окрему БД, PRAGMA integrity_check та читання списків. Для відкату зупинити запис, повернути перевірену версію і сумісну копію.
4. Перевірити дію з двох профілів, перезапуск, відмову сторонньому Host, прострочену сесію й обмеження запитів. Не відкривати сервіс для загального користування без політики видалення даних і способу відновлення прав.

Межі MVP — створення за приватним кодом, керування лише в початковій сесії. Гостьове посилання фактично надає право забронювати будь-які позиції. Відкликання, самостійне скасування та відновлення власника відсутні. Не збирати персональні чи платіжні дані. CI не виконує деплой.

Довідка — [Flask](https://flask.palletsprojects.com/en/stable/web-security/), [CSRF](https://flask-wtf.readthedocs.io/en/1.2.x/csrf/), [SQLite](https://www.sqlite.org/lang_transaction.html).
