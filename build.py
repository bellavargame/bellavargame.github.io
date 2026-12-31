#!/usr/bin/env python3
"""Writes the pages of the Bellavar site into docs/. Run: python3 build.py"""
from pathlib import Path

EMAIL = "bellavar.game@gmail.com"      # public support address
PUBLISHER = {"en": "Viktoriia Serhiieva", "uk": "Вікторія Сергієва"}  # responsible for the data
UPDATED = {"en": "December 30, 2026", "uk": "30 грудня 2026 року"}

OUT = Path(__file__).parent / "docs"
FIREBASE = "https://firebase.google.com/support/privacy"

T = {
"en": dict(home="Game", support="Support", privacy="Privacy", other="Українська", skip="Skip to content"),
"uk": dict(home="Гра", support="Підтримка", privacy="Приватність", other="English", skip="Перейти до змісту"),
}

HOME = {
"en": dict(title="Bellavar: Ancient City Builder", desc="An offline city builder for iPhone, iPad, and Mac. Lay out streets, feed your people, and trade by land and sea.",
  h1="Build. Trade. Prosper.", lead="Bellavar is an ancient city builder for iPhone, iPad, and Mac. Start with a road and a few homes, and grow a city that lives from its land and its trade.",
  soon="Coming soon to the App Store", alt="A coastal city in Bellavar with red roofs, a lighthouse, a harbor, and wheat fields",
  a=("Watch your streets grow up", "Homes improve when people have water, food, and goods from the market. Simple huts become fine houses, and the street you drew an hour ago is hardly the same place.", "Carts carry every load along your roads, so where you build matters.", "A street with homes of different levels, market stalls, and granaries"),
  b=("Trade what your land gives you", "Decide what to sell, what to buy, and how much to keep. Towns such as Karsos and Velora want different goods, and a city by the sea can welcome ships.", "Too busy building? Let the city sell its surplus for you.", "The trade screen with two towns and a list of goods to sell or buy"),
  lands="Every region asks for a different city",
  regions=[("River Valley","Broad fields along a winding river."),("Coastal Bay","Sheltered bays on an open sea."),("Sunlit Highlands","Dry, open country under a hot sun."),("Rocky Foothills","Pockets of land between bare rocks."),("Woodland Basin","Clearings and lakes in deep forest.")],
  price="Free to play, with one optional purchase",
  free=("Free","River Valley and two missions, without limits of time. Play as long as you like."),
  full=("Full game","More regions and missions. Bought once for iPhone, iPad, and Mac, with Family Sharing."),
  promise="No ads, no subscription, no waiting timers. The game plays offline; only the purchase itself needs a connection."),
"uk": dict(title="Bellavar: стародавнє місто", desc="Містобудівна гра без інтернету для iPhone, iPad і Mac. Прокладайте вулиці, годуйте мешканців і торгуйте суходолом та морем.",
  h1="Будуйте. Торгуйте. Процвітайте.", lead="Bellavar — гра про будівництво стародавнього міста для iPhone, iPad і Mac. Почніть із дороги та кількох домівок і виростіть місто, яке живе зі своєї землі й торгівлі.",
  soon="Незабаром в App Store", alt="Прибережне місто в Bellavar: червоні дахи, маяк, гавань і пшеничні поля",
  a=("Вулиці ростуть у вас на очах", "Домівки кращають, коли люди мають воду, їжу й товари з ринку. Прості хатини стають гарними будинками, і вулицю, яку ви проклали годину тому, вже не впізнати.", "Кожен вантаж їде возом вашими дорогами, тож важливо, де саме ви будуєте.", "Вулиця з домівками різних рівнів, ринковими наметами й коморами"),
  b=("Торгуйте тим, що дає ваша земля", "Вирішуйте, що продавати, що купувати й скільки лишати собі. Карсосу й Велорі потрібні різні товари, а місто біля моря може приймати кораблі.", "Зайняті будівництвом? Місто може продавати надлишок саме.", "Екран торгівлі з двома містами та списком товарів"),
  lands="Кожен регіон потребує іншого міста",
  regions=[("Річкова долина","Широкі поля вздовж звивистої річки."),("Прибережна затока","Захищені затоки біля відкритого моря."),("Сонячне нагір'я","Суха відкрита місцина під гарячим сонцем."),("Скелясте передгір'я","Клаптики землі між голими скелями."),("Лісова улоговина","Галявини й озера в густому лісі.")],
  price="Грайте безкоштовно, з однією покупкою за бажанням",
  free=("Безкоштовно","Річкова долина і дві місії без обмежень у часі. Грайте скільки завгодно."),
  full=("Повна гра","Більше регіонів і місій. Одна покупка для iPhone, iPad і Mac, із сімейним доступом."),
  promise="Без реклами, підписок і таймерів очікування. Гра працює без інтернету, з'єднання потрібне лише для самої покупки."),
}
PICTURES = ["river", "coast-small", "highlands", "foothills", "woodland"]

SUPPORT = {
"en": ("Support", "Help with Bellavar on iPhone, iPad, and Mac.", """
<div class="sum"><p>Write to us at {mail}.</p><p>Please tell us your device, the system version, and what happened just before the problem. A screenshot helps. You can write in English or Ukrainian.</p></div>
<h2>Purchases</h2>
<details><summary>I bought the full game, but it is locked</summary><p>Open <b>Full game</b> in the main menu and choose <b>Restore purchases</b>. Use the same Apple Account that made the purchase, and stay connected to the internet while you do it.</p></details>
<details><summary>Does one purchase work on all my devices?</summary><p>Yes. It covers iPhone, iPad, and Mac with the same Apple Account. On each new device, choose <b>Restore purchases</b> if the full game is not open yet. The purchase also supports Family Sharing.</p></details>
<details><summary>My purchase is waiting for approval</summary><p>If your family uses Ask to Buy, the family organizer must approve the purchase first. The full game then opens by itself.</p></details>
<details><summary>How do I get a refund?</summary><p>Apple handles all payments and refunds. Ask for one at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Cities you have already started stay playable.</p></details>
<h2>Cities and saves</h2>
<details><summary>Where are my cities kept?</summary><p>Only on your device. The game saves automatically, and you can also save by hand. You find everything under <b>Saved cities</b> in the main menu.</p></details>
<details><summary>Can I continue a city on another device?</summary><p>Not at the moment. Cities do not move between devices.</p></details>
<details><summary>What happens if I delete the game?</summary><p>Your cities are deleted with it, and we cannot bring them back, because we have no copy. Your purchase is safe and can be restored.</p></details>
<details><summary>The game says that a save is damaged or comes from a newer version</summary><p>If a save is damaged, the game tries to open the one before it. If a save comes from a newer version, the city is safe: update the game to open it.</p></details>
<h2>Playing</h2>
<details><summary>Do I need the internet?</summary><p>No. You need it only to buy or restore the full game, and to send statistics and crash reports if you agreed to that.</p></details>
<details><summary>Which devices are supported?</summary><p>iPhone with iOS 18 or later, iPad with iPadOS 18 or later, and Mac with macOS 15 or later.</p></details>
<details><summary>How do I change the language?</summary><p>Open <b>Settings</b> in the main menu and choose <b>Language</b>. The game speaks ten languages.</p></details>
<details><summary>How do I stop sending statistics or crash reports?</summary><p>Open <b>Settings</b>, then <b>Privacy</b>, and turn off either switch. More in the <a href="../privacy/">privacy policy</a>.</p></details>
"""),
"uk": ("Підтримка", "Допомога з Bellavar на iPhone, iPad і Mac.", """
<div class="sum"><p>Пишіть нам на {mail}.</p><p>Вкажіть, будь ласка, пристрій, версію системи й що сталося безпосередньо перед проблемою. Знімок екрана допоможе. Писати можна українською або англійською.</p></div>
<h2>Покупки</h2>
<details><summary>Повну гру куплено, але вона закрита</summary><p>Відкрийте <b>Повна гра</b> в головному меню й виберіть <b>Відновити покупки</b>. Потрібен той самий обліковий запис Apple, з якого зроблено покупку, та з'єднання з інтернетом.</p></details>
<details><summary>Чи діє одна покупка на всіх моїх пристроях?</summary><p>Так. Вона діє на iPhone, iPad і Mac з тим самим обліковим записом Apple. Якщо на новому пристрої повна гра ще закрита, виберіть <b>Відновити покупки</b>. Покупка також підтримує сімейний доступ.</p></details>
<details><summary>Моя покупка чекає на схвалення</summary><p>Якщо у вашій родині ввімкнено запит на покупку, її спершу має схвалити організатор сімейної групи. Після цього повна гра відкриється сама.</p></details>
<details><summary>Як повернути гроші?</summary><p>Усі платежі та повернення обробляє Apple. Подайте запит на <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Уже розпочаті міста лишаться доступними.</p></details>
<h2>Міста та збереження</h2>
<details><summary>Де зберігаються мої міста?</summary><p>Лише на вашому пристрої. Гра зберігається автоматично, але можна зберегти й вручну. Усе є в розділі <b>Збережені міста</b> в головному меню.</p></details>
<details><summary>Чи можна продовжити місто на іншому пристрої?</summary><p>Поки що ні. Міста не переносяться між пристроями.</p></details>
<details><summary>Що буде, якщо видалити гру?</summary><p>Міста видаляться разом із нею, і ми не зможемо їх повернути, бо не маємо копії. Покупка не зникне, її можна відновити.</p></details>
<details><summary>Гра пише, що збереження пошкоджене або з новішої версії</summary><p>Якщо збереження пошкоджене, гра спробує відкрити попереднє. Якщо воно з новішої версії, місто в безпеці: оновіть гру, щоб його відкрити.</p></details>
<h2>Гра</h2>
<details><summary>Чи потрібен інтернет?</summary><p>Ні. Він потрібен лише для покупки чи відновлення повної гри, а також для надсилання статистики та звітів про збої, якщо ви на це погодилися.</p></details>
<details><summary>Які пристрої підтримуються?</summary><p>iPhone з iOS 18 або новішою, iPad з iPadOS 18 або новішою та Mac з macOS 15 або новішою.</p></details>
<details><summary>Як змінити мову?</summary><p>Відкрийте <b>Налаштування</b> в головному меню й виберіть <b>Мова</b>. Гра доступна десятьма мовами.</p></details>
<details><summary>Як припинити надсилати статистику або звіти про збої?</summary><p>Відкрийте <b>Налаштування</b>, потім <b>Приватність</b> і вимкніть будь-який із двох перемикачів. Докладніше в <a href="../privacy/">політиці приватності</a>.</p></details>
"""),
}

PRIVACY = {
"en": ("Privacy policy", "What Bellavar collects, only with your consent, and how to stop it.", """
<p class="date">Last updated: {date}</p>
<div class="sum"><p>Bellavar has no accounts, no ads, and no tracking. Your cities stay on your device.</p><p>If you agree, the game sends statistics about play and reports about crashes. If you do not agree, it sends neither, and the game stays the same.</p></div>
<h2>Who is responsible</h2><p>{name} publishes Bellavar and is responsible for the data described here. Contact: {mail}.</p>
<h2>What stays on your device</h2><p>Your cities, their names, your saves, and your settings are kept on your device. We never receive them. If you back up your device, Apple may include them in your backup.</p>
<h2>What the game sends if you agree</h2>
<p>The game asks once, before it sends anything. Statistics and crash reports each have their own switch.</p>
<h3>Game statistics</h3><ul>
<li>What you reach in the game: for example, the region chosen, the stage of the city, goals, missions, and debts, with the month in the game and ranges of population</li>
<li>How long you played, at which speed, and how often you saved or loaded</li>
<li>Whether the full game was offered or bought</li>
<li>Technical details: device model, system version, version of the game, language, and an approximate location, such as country or city, that Google derives from the internet address</li>
<li>A random number for this installation of the game</li></ul>
<p>We use them to see where players get stuck and to improve the balance of the game.</p>
<h3>Crash reports</h3><ul>
<li>The place in the code where the game stopped, and the state of the game's program at that moment</li>
<li>Device model, system version, version of the game, and free memory and storage</li>
<li>Random numbers for this installation of the game</li></ul>
<p>We use them only to find and fix faults.</p>
<h3>What is never sent</h3><p>We do not send your name, e-mail address, names of your cities, anything you type in the game, or an advertising identifier. We do not use the data for ads, do not sell it, and do not follow you across other apps or websites.</p>
<h2>Who receives the data</h2><p>Statistics are processed by Google Analytics for Firebase and crash reports by Firebase Crashlytics, both services of Google, on our behalf. Google may process data in the United States and other countries and uses standard contractual clauses for such transfers. Read more in <a href="{firebase}">Firebase's privacy information</a>.</p>
<h2>How long it is kept</h2><p>Crash reports and their random numbers are kept for 90 days before Google begins to remove them. Statistics that belong to a random number are kept for no longer than 14 months. Totals that point to no installation may be kept longer.</p>
<h2>How to change your mind</h2><p>Open <b>Settings</b>, then <b>Privacy</b>, and turn off either switch. Sending stops at once. Turning off statistics also resets the random number they use, and turning off crash reports deletes those that have not been sent. This does not affect data sent earlier.</p>
<h2>Legal basis and your rights</h2><p>We process statistics and crash reports only with your consent. Depending on where you live, you may have the right to see, correct, or delete your data, to restrict its use, to receive a copy, and to complain to your data protection authority. Write to {mail}. Because the data carries no name, we may be unable to tell which of it is yours.</p>
<h2>Purchases</h2><p>Apple handles payment. We never see your card or your Apple Account. Apple gives us sales reports without names and, if you share analytics with app developers in the settings of your device, statistics and crash reports of its own. Apple's privacy policy applies to these.</p>
<h2>When you write to us</h2><p>We use your address and message only to answer you, and delete them when they are no longer needed. You can ask us to delete them sooner.</p>
<h2>Children</h2><p>Bellavar is made for a general audience and not directed at children. We do not knowingly collect personal data from children. If you are a parent and have a question, write to us.</p>
<h2>This website</h2><p>The site uses no cookies, statistics, or outside scripts. It is hosted by GitHub Pages, and GitHub may log the internet addresses of visitors for security. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>
<h2>Changes</h2><p>If this policy changes, we publish the new version here with a new date. If the game is to collect more than you agreed to, it will ask you again.</p>
"""),
"uk": ("Політика приватності", "Що збирає Bellavar, лише за вашою згодою, і як це припинити.", """
<p class="date">Останнє оновлення: {date}</p>
<div class="sum"><p>У Bellavar немає облікових записів, реклами й відстеження. Ваші міста лишаються на вашому пристрої.</p><p>Якщо ви погодитеся, гра надсилатиме статистику гри та звіти про збої. Якщо ні, вона не надсилатиме нічого з цього, а сама гра не зміниться.</p></div>
<h2>Хто відповідає за дані</h2><p>Видавець Bellavar, відповідальний за описані тут дані: {name}. Контакт: {mail}.</p>
<h2>Що лишається на вашому пристрої</h2><p>Ваші міста, їхні назви, збереження й налаштування зберігаються на вашому пристрої. Ми їх ніколи не отримуємо. Якщо ви створюєте резервну копію пристрою, Apple може додати їх до неї.</p>
<h2>Що гра надсилає, якщо ви погодилися</h2>
<p>Гра запитує один раз, перш ніж щось надіслати. Статистика й звіти про збої мають окремі перемикачі.</p>
<h3>Статистика гри</h3><ul>
<li>Чого ви досягли у грі: наприклад, вибраний регіон, етап міста, цілі, місії та борги, з ігровим місяцем і приблизною кількістю населення</li>
<li>Скільки ви грали, на якій швидкості та як часто зберігали чи завантажували гру</li>
<li>Чи була запропонована або куплена повна гра</li>
<li>Технічні відомості: модель пристрою, версія системи, версія гри, мова та приблизне розташування, як-от країна чи місто, яке Google визначає за інтернет-адресою</li>
<li>Випадковий номер цього встановлення гри</li></ul>
<p>Це допомагає нам бачити, де гра стає незрозумілою, і поліпшувати її баланс.</p>
<h3>Звіти про збої</h3><ul>
<li>Місце в коді, де гра зупинилася, і стан програми в ту мить</li>
<li>Модель пристрою, версія системи, версія гри, вільна пам'ять і місце у сховищі</li>
<li>Випадкові номери цього встановлення гри</li></ul>
<p>Ми використовуємо їх лише для пошуку й виправлення помилок.</p>
<h3>Що не надсилається ніколи</h3><p>Ми не надсилаємо ваше ім'я, електронну адресу, назви ваших міст, введений у грі текст чи рекламний ідентифікатор. Ми не використовуємо дані для реклами, не продаємо їх і не стежимо за вами в інших програмах чи на сайтах.</p>
<h2>Хто отримує дані</h2><p>Статистику обробляє Google Analytics for Firebase, а звіти про збої — Firebase Crashlytics. Обидві служби належать Google і діють за нашим дорученням. Google може обробляти дані у США та інших країнах і застосовує для цього стандартні договірні умови. Докладніше в <a href="{firebase}">інформації Firebase про приватність</a>.</p>
<h2>Як довго зберігаються дані</h2><p>Звіти про збої та їхні випадкові номери зберігаються 90 днів, після чого Google починає їх видаляти. Статистика, пов'язана з випадковим номером, зберігається не довше ніж 14 місяців. Загальні підсумки, які не вказують на жодне встановлення, можуть зберігатися довше.</p>
<h2>Як змінити рішення</h2><p>Відкрийте <b>Налаштування</b>, потім <b>Приватність</b> і вимкніть будь-який із перемикачів. Надсилання припиниться відразу. Вимкнення статистики також скидає її випадковий номер, а вимкнення звітів про збої видаляє ще не надіслані. На дані, надіслані раніше, це не впливає.</p>
<h2>Правова підстава та ваші права</h2><p>Ми обробляємо статистику та звіти про збої лише за вашою згодою. Залежно від місця проживання ви можете мати право переглянути, виправити чи видалити свої дані, обмежити їх використання, отримати копію та поскаржитися до органу із захисту даних. Пишіть на {mail}. Оскільки дані не містять імені, ми можемо не мати змоги визначити, які з них ваші.</p>
<h2>Покупки</h2><p>Платежі обробляє Apple. Ми не бачимо ні вашої картки, ні облікового запису Apple. Apple надає нам звіти про продажі без імен, а якщо в налаштуваннях пристрою ви ділитеся аналітикою з розробниками, то й власну статистику та звіти про збої. На них поширюється політика приватності Apple.</p>
<h2>Коли ви нам пишете</h2><p>Вашу адресу й повідомлення ми використовуємо лише для відповіді та видаляємо, коли вони більше не потрібні. Ви можете попросити видалити їх раніше.</p>
<h2>Діти</h2><p>Bellavar створено для широкої аудиторії, а не спеціально для дітей. Ми свідомо не збираємо персональних даних дітей. Якщо у вас як у батьків є запитання, напишіть нам.</p>
<h2>Цей сайт</h2><p>Сайт не використовує файлів cookie, статистики чи сторонніх скриптів. Він розміщений на GitHub Pages, і GitHub може записувати інтернет-адреси відвідувачів заради безпеки. Див. <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">заяву GitHub про приватність</a>.</p>
<h2>Зміни</h2><p>Якщо ця політика зміниться, ми опублікуємо тут нову версію з новою датою. Якщо гра збиратиме більше, ніж ви дозволили, вона запитає вас знову.</p>
"""),
}


def page(lang, name, title, desc, body):
    t, path = T[lang], ("uk/" if lang == "uk" else "") + ("" if name == "home" else name + "/")
    root = "../" * path.count("/") or "./"
    base = root + ("uk/" if lang == "uk" else "")
    twin = root + ("" if lang == "uk" else "uk/") + ("" if name == "home" else name + "/")
    other = "en" if lang == "uk" else "uk"
    links = "".join(f'<a href="{base}{"" if n == "home" else n + "/"}"{" aria-current=page" if n == name else ""}>{t[n]}</a>' for n in ("home", "support", "privacy"))
    full = title if name == "home" else f"{title} · Bellavar"
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#363c25">
<link rel="icon" href="{root}img/icon.png">
<link rel="apple-touch-icon" href="{root}img/icon.png">
<link rel="alternate" hreflang="{other}" href="{twin}">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header><nav class="in"><a class="brand" href="{base}"><img src="{root}img/emblem.svg" width="34" height="34" alt="">Bellavar</a>{links}<a href="{twin}" lang="{other}">{t["other"]}</a></nav></header>
<main id="main">{body.replace("{root}", root)}</main>
<footer><div class="in"><span>© 2026 Bellavar</span>{links}</div></footer>
</body>
</html>
"""
    file = OUT / path / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(html, encoding="utf-8")


def home(h):
    pair = lambda p, img, cls: f'<section class="{cls}"><div class="in pair"><div><h2>{p[0]}</h2><p>{p[1]}</p><p>{p[2]}</p></div><img src="{{root}}img/{img}.webp" width="1600" height="736" loading="lazy" alt="{p[3]}"></div></section>'
    lands = "".join(f'<li><img src="{{root}}img/{i}.webp" width="1500" height="844" loading="lazy" alt=""><h3>{n}</h3><p>{d}</p></li>' for i, (n, d) in zip(PICTURES, h["regions"]))
    return f"""
<div class="hero"><img src="{{root}}img/coast.webp" srcset="{{root}}img/coast-small.webp 1200w, {{root}}img/coast.webp 2400w" sizes="100vw" width="2400" height="1350" alt="{h["alt"]}">
<div class="in"><h1>{h["h1"]}</h1><div><p>{h["lead"]}</p><p class="soon">{h["soon"]}</p></div></div></div>
{pair(h["a"], "street", "")}{pair(h["b"], "trade", "sand")}
<section><div class="in"><h2>{h["lands"]}</h2><ul class="lands">{lands}</ul></div></section>
<section class="price"><div class="in"><h2>{h["price"]}</h2><div><h3>{h["free"][0]}</h3><p>{h["free"][1]}</p></div><div><h3>{h["full"][0]}</h3><p>{h["full"][1]}</p></div><p>{h["promise"]}</p></div></section>
"""


for lang, t in T.items():
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    name = PUBLISHER[lang]
    page(lang, "home", HOME[lang]["title"], HOME[lang]["desc"], home(HOME[lang]))
    for key, texts in (("support", SUPPORT), ("privacy", PRIVACY)):
        title, desc, body = texts[lang]
        for a, b in (("{mail}", mail), ("{name}", name), ("{date}", UPDATED[lang]), ("{firebase}", FIREBASE)): body = body.replace(a, b)
        page(lang, key, title, desc, f'<div class="text"><h1>{title}</h1>{body}</div>')
