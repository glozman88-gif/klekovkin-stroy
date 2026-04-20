#!/usr/bin/env python3
"""
Build static multi-page site for Клековкин-Строй.
Run: python3 build.py
Outputs: index.html, projects.html, about.html, mortgage.html, news.html,
         contacts.html, privacy.html, 6 project detail pages, 3 news articles.
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV = [
    ("index.html",       "Главная"),
    ("projects.html",    "Жилые комплексы"),
    ("mortgage.html",    "Ипотека"),
    ("about.html",       "О компании"),
    ("news.html",        "Новости"),
    ("contacts.html",    "Контакты"),
]

def page(filename, title, description, body, active=None, extra_head=""):
    nav_html = "".join(
        f'<a href="{href}" class="{"active" if active==href else ""}">{label}</a>'
        for href, label in NAV if href != "index.html"
    )
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra_head}
</head>
<body>
<header class="header">
  <div class="container header__inner">
    <a href="index.html" class="logo" aria-label="Клековкин-Строй">
      <span class="logo__mark">K<span class="logo__dot">•</span>S</span>
      <span class="logo__text">
        <strong>Клековкин<span class="accent">-Строй</span></strong>
        <small>застройщик · новостройки</small>
      </span>
    </a>
    <nav class="nav">{nav_html}</nav>
    <div class="header__cta">
      <a href="tel:+74951234567" class="phone">+7 (495) 123-45-67</a>
      <button class="btn btn--primary" data-open="callback">Перезвоните мне</button>
    </div>
    <button class="burger" aria-label="Меню" id="burger"><span></span><span></span><span></span></button>
  </div>
</header>

{body}

<footer class="footer">
  <div class="container footer__grid">
    <div class="footer__col">
      <a href="index.html" class="logo logo--footer">
        <span class="logo__mark">K<span class="logo__dot">•</span>S</span>
        <span class="logo__text"><strong>Клековкин<span class="accent">-Строй</span></strong><small>застройщик · новостройки</small></span>
      </a>
      <p class="muted">Продажа квартир в&nbsp;новостройках от&nbsp;застройщика. Работаем по&nbsp;214-ФЗ, эскроу-счета.</p>
    </div>
    <div class="footer__col">
      <h5>Разделы</h5>
      <a href="projects.html">Жилые комплексы</a>
      <a href="mortgage.html">Ипотека</a>
      <a href="about.html">О&nbsp;компании</a>
      <a href="news.html">Новости</a>
      <a href="contacts.html">Контакты</a>
    </div>
    <div class="footer__col">
      <h5>Клиентам</h5>
      <a href="mortgage.html#programs">Программы ипотеки</a>
      <a href="mortgage.html#tradein">Трейд-ин</a>
      <a href="mortgage.html#installment">Рассрочка</a>
      <a href="mortgage.html#matkap">Материнский капитал</a>
      <a href="about.html#docs">Документы</a>
    </div>
    <div class="footer__col">
      <h5>Контакты</h5>
      <a href="tel:+74951234567">+7 (495) 123-45-67</a>
      <a href="mailto:info@klekovkin-stroy.example">info@klekovkin-stroy.example</a>
      <p class="muted small">г. Москва, Пресненская наб., 12<br>пн–пт 9:00–20:00</p>
    </div>
  </div>
  <div class="container footer__bottom">
    <small>© 2026 Клековкин-Строй. Все права защищены. Сайт носит информационный характер и&nbsp;не&nbsp;является публичной офертой.</small>
    <small><a href="privacy.html">Политика конфиденциальности</a></small>
  </div>
</footer>

<div class="modal" id="modal" hidden>
  <div class="modal__backdrop" data-close></div>
  <div class="modal__body" role="dialog" aria-modal="true">
    <button class="modal__close" data-close aria-label="Закрыть">×</button>
    <h3>Заказать звонок</h3>
    <p>Менеджер свяжется с&nbsp;вами в&nbsp;течение 15&nbsp;минут.</p>
    <form class="form" onsubmit="event.preventDefault(); submitForm(this);">
      <label><span>Имя</span><input type="text" name="name" required></label>
      <label><span>Телефон</span><input type="tel" name="phone" required></label>
      <label class="check"><input type="checkbox" required> Согласен с&nbsp;обработкой персональных данных</label>
      <button class="btn btn--primary btn--lg" type="submit">Жду звонка</button>
    </form>
  </div>
</div>
<div class="toast" id="toast" hidden></div>
<script src="app.js"></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", filename)


# ============================================================
# PROJECTS DATA
# ============================================================
PROJECTS = [
    {
        "slug":"park-severny", "name":"Парк Северный",
        "tag":"Комфорт+ · 2027", "price_from":"5,9 млн ₽",
        "short":"Монолит, благоустроенный двор, подземный паркинг. 3&nbsp;очереди.",
        "hero":"https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1493663284031-b7e3aefcae8e?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"г. Москва, СЗАО, ул. Параллельная, 12–18",
        "metro":"Войковская · 8 мин пешком",
        "deadline":"IV квартал 2027",
        "class":"Комфорт+",
        "tech":"Монолит-кирпич",
        "floors":"14–22",
        "apartments":"1 240 квартир",
        "parking":"Подземный · 480 м/м",
        "description":"""Камерный квартал из&nbsp;четырёх монолитных корпусов на&nbsp;границе с&nbsp;Химкинским лесопарком.
Двор без&nbsp;машин, детские и&nbsp;спортивные площадки по&nbsp;проекту бюро «Северный&nbsp;Сад».
В&nbsp;отделке мест общего пользования — натуральный камень и&nbsp;дубовый шпон.
Школа на&nbsp;1&nbsp;100 мест и&nbsp;два детских сада — внутри квартала.""",
        "features":[
            "Закрытый двор без&nbsp;машин",
            "Собственная школа и&nbsp;детсады",
            "Smart-дом в&nbsp;каждой квартире",
            "Зарядки для электромобилей",
            "Клубная кровля с&nbsp;зонами отдыха",
            "Колясочные и&nbsp;кладовые на&nbsp;этаже",
        ],
    },
    {
        "slug":"rechnoy-kvartal", "name":"Речной Квартал",
        "tag":"Бизнес · 2026", "price_from":"12,4 млн ₽",
        "short":"Набережная, видовые этажи, премиальные материалы отделки.",
        "hero":"https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1460317442991-0ec209397118?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"г. Москва, ЮАО, Нагатинская наб., 22",
        "metro":"Технопарк · 12 мин пешком",
        "deadline":"III квартал 2026",
        "class":"Бизнес",
        "tech":"Монолит",
        "floors":"18–27",
        "apartments":"640 квартир",
        "parking":"2-уровневый подземный · 640 м/м",
        "description":"""Клубный дом у&nbsp;воды с&nbsp;собственной 400-метровой набережной.
Панорамное остекление в&nbsp;пол, французские балконы, авторский lobby с&nbsp;консьерж-сервисом 24/7.
Квартиры площадью от&nbsp;52 до&nbsp;220&nbsp;м² с&nbsp;отделкой white-box.""",
        "features":[
            "Видовые квартиры с&nbsp;53&nbsp;этажа",
            "Собственная набережная",
            "Консьерж и&nbsp;ресепшн 24/7",
            "SPA и&nbsp;фитнес для резидентов",
            "Закрытая территория, охрана",
            "Гостевой паркинг на&nbsp;40 м/м",
        ],
    },
    {
        "slug":"solnechny-bereg", "name":"Солнечный Берег",
        "tag":"Комфорт · 2028", "price_from":"6,4 млн ₽",
        "short":"Квартал с&nbsp;собственным парком, школой и&nbsp;детским садом.",
        "hero":"https://images.unsplash.com/photo-1460317442991-0ec209397118?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1484154218962-a197022b5858?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"Московская обл., г. Красногорск, ул. Солнечная, 1",
        "metro":"Мякинино · 15 мин на автобусе",
        "deadline":"II квартал 2028",
        "class":"Комфорт",
        "tech":"Монолит-кирпич",
        "floors":"9–17",
        "apartments":"2 180 квартир",
        "parking":"Наземный и&nbsp;подземный · 1&nbsp;620 м/м",
        "description":"""Большой квартал в&nbsp;21&nbsp;километре от&nbsp;МКАД с&nbsp;собственным благоустроенным парком.
Архитектура — спокойные пастельные фасады, клинкер, скатные кровли.
Планировки&nbsp;— от&nbsp;студий 22&nbsp;м² до&nbsp;4-комнатных евроформата 112&nbsp;м².""",
        "features":[
            "Собственный парк 6&nbsp;га",
            "Школа, 2 детских сада, поликлиника",
            "Торговая галерея на&nbsp;стилобате",
            "Пешеходный бульвар",
            "Велосипедные дорожки",
            "Озёрная зона отдыха рядом",
        ],
    },
    {
        "slug":"green-park", "name":"Green Park",
        "tag":"Комфорт · 2026", "price_from":"7,2 млн ₽",
        "short":"Европейский двор без&nbsp;машин, панорамные окна, smart-дом.",
        "hero":"https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1567767292278-a4f21aa2d36e?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1493663284031-b7e3aefcae8e?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"г. Москва, САО, ул. Парковая, 8",
        "metro":"Водный стадион · 10 мин пешком",
        "deadline":"IV квартал 2026",
        "class":"Комфорт",
        "tech":"Монолит",
        "floors":"12–18",
        "apartments":"780 квартир",
        "parking":"Подземный · 420 м/м",
        "description":"""Квартал с&nbsp;авторской архитектурой и&nbsp;собственной зелёной зоной.
Второй этаж-стилобат отдан под лаундж, коворкинг, переговорные и&nbsp;зону для праздников.
Каждая квартира&nbsp;— со&nbsp;smart-системой включено в&nbsp;стоимость.""",
        "features":[
            "Smart-дом в&nbsp;стоимости",
            "Коворкинг и&nbsp;лаундж",
            "Двор-парк 1,8&nbsp;га",
            "Панорамные окна в&nbsp;пол",
            "Приточная вентиляция в&nbsp;каждой квартире",
            "Шумозащитные окна",
        ],
    },
    {
        "slug":"yablonevy-sad", "name":"Яблоневый Сад",
        "tag":"Эконом · 2027", "price_from":"4,8 млн ₽",
        "short":"Спокойный район, развитая инфраструктура, отделка «под&nbsp;ключ».",
        "hero":"https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1560185007-cde436f6a4d0?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"Московская обл., г. Балашиха, мкр. Яблоневый Сад",
        "metro":"Новокосино · 20 мин на автобусе",
        "deadline":"I квартал 2027",
        "class":"Эконом",
        "tech":"Панель-каркас",
        "floors":"17",
        "apartments":"3 400 квартир",
        "parking":"Наземный · 1 800 м/м",
        "description":"""Большой жилой микрорайон в&nbsp;окружении лесопарка и&nbsp;яблоневых садов.
Отделка «под&nbsp;ключ» в&nbsp;каждой квартире, готовая к&nbsp;заезду: обои, ламинат, сантехника.
Подходит для семейной ипотеки и&nbsp;материнского капитала.""",
        "features":[
            "Отделка «под&nbsp;ключ» в&nbsp;стоимости",
            "Низкий первоначальный взнос",
            "3 школы и&nbsp;5 детсадов в&nbsp;шаговой доступности",
            "Авто- и&nbsp;велодорожки",
            "Большой парк с&nbsp;прудом",
            "Своя поликлиника на&nbsp;территории",
        ],
    },
    {
        "slug":"vysota-centr", "name":"Высота Центр",
        "tag":"Бизнес · 2028", "price_from":"14,9 млн ₽",
        "short":"Высотный квартал в&nbsp;центре, рестораны и&nbsp;коворкинг на&nbsp;стилобате.",
        "hero":"https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=1920&q=80",
        "gallery":[
            "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80",
        ],
        "address":"г. Москва, ЦАО, Пресненская наб., 12",
        "metro":"Выставочная · 4 мин пешком",
        "deadline":"III квартал 2028",
        "class":"Бизнес",
        "tech":"Монолит, стекло-металлокомпозит",
        "floors":"36–42",
        "apartments":"510 квартир",
        "parking":"3-уровневый подземный · 650 м/м",
        "description":"""Два высотных корпуса в&nbsp;деловом центре Москвы.
Внизу&nbsp;— коммерческий стилобат с&nbsp;ресторанами, коворкингом и&nbsp;фитнесом.
Видовые квартиры от&nbsp;52&nbsp;м² до&nbsp;пентхаусов 380&nbsp;м² с&nbsp;террасой.""",
        "features":[
            "Пентхаусы с&nbsp;террасами",
            "Коворкинг 1&nbsp;200&nbsp;м²",
            "Рестораны и&nbsp;ритейл на&nbsp;1–3 этажах",
            "Фитнес и&nbsp;бассейн для резидентов",
            "Консьерж и&nbsp;valet parking",
            "Видовые лифтовые холлы",
        ],
    },
]

# ============================================================
# SHARED MODAL / CALLBACK CTA BLOCK
# ============================================================
CTA_BLOCK = """
<section class="cta">
  <div class="container cta__inner">
    <div class="cta__text">
      <h2>Получить подборку квартир</h2>
      <p>Оставьте контакты — менеджер подберёт 3–5&nbsp;вариантов под&nbsp;ваш бюджет и&nbsp;пришлёт в&nbsp;мессенджер в&nbsp;течение часа.</p>
      <ul class="contacts">
        <li><b>Телефон:</b> <a href="tel:+74951234567">+7 (495) 123-45-67</a></li>
        <li><b>Email:</b> <a href="mailto:info@klekovkin-stroy.example">info@klekovkin-stroy.example</a></li>
        <li><b>Офис:</b> г. Москва, Пресненская наб., 12 (тестовый адрес)</li>
      </ul>
    </div>
    <form class="form" onsubmit="event.preventDefault(); submitForm(this);">
      <h3>Записаться на просмотр</h3>
      <label><span>Ваше имя</span><input type="text" name="name" required></label>
      <label><span>Телефон</span><input type="tel" name="phone" required placeholder="+7 ___ ___ __ __"></label>
      <label class="check"><input type="checkbox" required> Согласен с&nbsp;обработкой персональных данных</label>
      <button class="btn btn--primary btn--lg" type="submit">Отправить заявку</button>
    </form>
  </div>
</section>
"""

# ============================================================
# HOME PAGE
# ============================================================
def projects_cards_html():
    return "\n".join(f"""
      <article class="project">
        <a href="{p['slug']}.html" class="project__media" style="background-image:url('{p['gallery'][0]}')"></a>
        <div class="project__body">
          <span class="tag">{p['tag']}</span>
          <h3><a href="{p['slug']}.html" class="linkless">ЖК «{p['name']}»</a></h3>
          <p>{p['short']}</p>
          <div class="project__meta">
            <span>от {p['price_from']}</span>
            <a href="{p['slug']}.html" class="link">Подробнее →</a>
          </div>
        </div>
      </article>""" for p in PROJECTS)

HOME_BODY = f"""
<section class="hero">
  <div class="hero__bg" style="background-image:url('https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=1920&q=80')"></div>
  <div class="hero__overlay"></div>
  <div class="container hero__content">
    <div class="hero__text">
      <span class="badge">Новые квартиры · сдача 2026–2028</span>
      <h1>Квартиры в&nbsp;новостройках <span class="accent">от&nbsp;застройщика</span></h1>
      <p>Более 1200 квартир в&nbsp;6&nbsp;жилых комплексах. Рассрочка, ипотека от&nbsp;5,5%, господдержка и&nbsp;трейд-ин.</p>
      <div class="hero__actions">
        <a href="projects.html" class="btn btn--primary btn--lg">Подобрать квартиру</a>
        <a href="projects.html" class="btn btn--ghost btn--lg">Все ЖК</a>
      </div>
      <ul class="hero__stats">
        <li><strong>12&nbsp;лет</strong><span>на рынке</span></li>
        <li><strong>6&nbsp;ЖК</strong><span>в&nbsp;строительстве</span></li>
        <li><strong>8400+</strong><span>семей переехало</span></li>
        <li><strong>ДДУ 214-ФЗ</strong><span>эскроу-счета</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="search" id="catalog">
  <div class="container">
    <h2>Подберите квартиру</h2>
    <p class="section-sub">Фильтруйте по&nbsp;количеству комнат, бюджету и&nbsp;сроку сдачи</p>
    <form class="filter" onsubmit="event.preventDefault(); applyFilter();">
      <label><span>Комнат</span><select id="f-rooms"><option value="">Любое</option><option>Студия</option><option>1</option><option>2</option><option>3</option><option>4+</option></select></label>
      <label><span>Цена, ₽</span><select id="f-price"><option value="">Любая</option><option value="6">до 6 млн</option><option value="10">до 10 млн</option><option value="15">до 15 млн</option><option value="100">от 15 млн</option></select></label>
      <label><span>Срок сдачи</span><select id="f-term"><option value="">Любой</option><option>2026</option><option>2027</option><option>2028</option></select></label>
      <label><span>ЖК</span><select id="f-project"><option value="">Все</option>{''.join(f'<option>{p["name"]}</option>' for p in PROJECTS)}</select></label>
      <button class="btn btn--primary" type="submit">Показать <span id="count">12</span></button>
    </form>
    <div class="cards" id="apartments"></div>
    <div class="center mt-32"><a href="projects.html" class="btn btn--ghost btn--lg btn--dark">Смотреть все квартиры →</a></div>
  </div>
</section>

<section class="projects">
  <div class="container">
    <div class="section-head">
      <h2>Наши жилые комплексы</h2>
      <a href="projects.html" class="section-head__link">Все проекты →</a>
    </div>
    <div class="projects__grid">{projects_cards_html()}</div>
  </div>
</section>

<section class="advantages">
  <div class="container">
    <h2>Почему выбирают Клековкин-Строй</h2>
    <div class="adv-grid">
      <div class="adv"><div class="adv__num">01</div><h4>Работаем по&nbsp;214-ФЗ</h4><p>Все сделки — через эскроу-счета в&nbsp;банках-партнёрах.</p></div>
      <div class="adv"><div class="adv__num">02</div><h4>Сдаём в&nbsp;срок</h4><p>97% объектов сдано без&nbsp;задержек за&nbsp;последние 5&nbsp;лет.</p></div>
      <div class="adv"><div class="adv__num">03</div><h4>Ипотека от&nbsp;5,5%</h4><p>20&nbsp;банков-партнёров, IT-ипотека, семейная и&nbsp;господдержка.</p></div>
      <div class="adv"><div class="adv__num">04</div><h4>Трейд-ин вашей квартиры</h4><p>Засчитаем старое жильё в&nbsp;счёт нового без&nbsp;посредников.</p></div>
      <div class="adv"><div class="adv__num">05</div><h4>Своё&nbsp;СМР</h4><p>Контролируем качество на&nbsp;каждом этапе стройки.</p></div>
      <div class="adv"><div class="adv__num">06</div><h4>Сервис после&nbsp;ключей</h4><p>Собственная УК, гарантия на&nbsp;квартиру&nbsp;5&nbsp;лет.</p></div>
    </div>
  </div>
</section>

<section class="mortgage" id="mortgage-calc">
  <div class="container mortgage__inner">
    <div class="mortgage__text">
      <h2>Ипотечный калькулятор</h2>
      <p>Рассчитайте ежемесячный платёж за&nbsp;30&nbsp;секунд. Решение банка — за&nbsp;1&nbsp;день.</p>
      <ul class="ticks">
        <li>Семейная ипотека — 6%</li>
        <li>IT-ипотека — 5%</li>
        <li>Господдержка — 8%</li>
        <li>Без первоначального взноса</li>
      </ul>
      <p class="mt-16"><a href="mortgage.html" class="link">Все программы ипотеки →</a></p>
    </div>
    <form class="calc" onsubmit="event.preventDefault(); calcMortgage();">
      <label><span>Стоимость квартиры</span><input type="range" min="3000000" max="25000000" step="100000" value="8000000" id="m-price"><output id="m-price-out">8 000 000 ₽</output></label>
      <label><span>Первоначальный взнос</span><input type="range" min="0" max="10000000" step="100000" value="1500000" id="m-down"><output id="m-down-out">1 500 000 ₽</output></label>
      <label><span>Срок, лет</span><input type="range" min="5" max="30" step="1" value="20" id="m-term"><output id="m-term-out">20 лет</output></label>
      <label><span>Ставка, %</span><input type="range" min="4" max="18" step="0.1" value="6" id="m-rate"><output id="m-rate-out">6%</output></label>
      <div class="calc__result">
        <div><small>Ежемесячный платёж</small><strong id="m-monthly">—</strong></div>
        <div><small>Переплата</small><strong id="m-over">—</strong></div>
      </div>
      <button class="btn btn--primary btn--lg" type="submit" data-open="callback">Отправить заявку в&nbsp;банк</button>
    </form>
  </div>
</section>

<section class="news">
  <div class="container">
    <div class="section-head">
      <h2>Новости</h2>
      <a href="news.html" class="section-head__link">Все новости →</a>
    </div>
    <div class="news__grid">
      <article class="news-card">
        <a href="news-1.html" class="news-card__img" style="background-image:url('https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=900&q=80')"></a>
        <div class="news-card__body"><time>12 апреля 2026</time><h4><a href="news-1.html" class="linkless">Начались продажи в&nbsp;3-й очереди ЖК «Парк Северный»</a></h4><p>В&nbsp;продаже 280&nbsp;квартир — от&nbsp;студий до&nbsp;4-комнатных евроформата.</p></div>
      </article>
      <article class="news-card">
        <a href="news-2.html" class="news-card__img" style="background-image:url('https://images.unsplash.com/photo-1460472178825-e5240623afd5?auto=format&fit=crop&w=900&q=80')"></a>
        <div class="news-card__body"><time>3 апреля 2026</time><h4><a href="news-2.html" class="linkless">Снижение ставки по&nbsp;семейной ипотеке до&nbsp;5,7%</a></h4><p>Новое предложение банка-партнёра действует до&nbsp;31&nbsp;мая.</p></div>
      </article>
      <article class="news-card">
        <a href="news-3.html" class="news-card__img" style="background-image:url('https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=900&q=80')"></a>
        <div class="news-card__body"><time>28 марта 2026</time><h4><a href="news-3.html" class="linkless">Сдан дом&nbsp;№2 в&nbsp;ЖК «Green Park»</a></h4><p>Жильцы получают ключи, благоустройство двора завершено.</p></div>
      </article>
    </div>
  </div>
</section>

{CTA_BLOCK}
"""

# ============================================================
# PROJECTS CATALOG PAGE
# ============================================================
PROJECTS_BODY = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>Жилые комплексы</span></nav>
    <h1>Наши жилые комплексы</h1>
    <p class="lead">6&nbsp;проектов в&nbsp;Москве и&nbsp;Подмосковье — от&nbsp;квартир эконом-класса до&nbsp;пентхаусов бизнес-сегмента.</p>
  </div>
</section>

<section class="search">
  <div class="container">
    <form class="filter" onsubmit="event.preventDefault(); applyFilter();">
      <label><span>Комнат</span><select id="f-rooms"><option value="">Любое</option><option>Студия</option><option>1</option><option>2</option><option>3</option><option>4+</option></select></label>
      <label><span>Цена, ₽</span><select id="f-price"><option value="">Любая</option><option value="6">до 6 млн</option><option value="10">до 10 млн</option><option value="15">до 15 млн</option><option value="100">от 15 млн</option></select></label>
      <label><span>Срок сдачи</span><select id="f-term"><option value="">Любой</option><option>2026</option><option>2027</option><option>2028</option></select></label>
      <label><span>ЖК</span><select id="f-project"><option value="">Все</option>{''.join(f'<option>{p["name"]}</option>' for p in PROJECTS)}</select></label>
      <button class="btn btn--primary" type="submit">Показать <span id="count">12</span></button>
    </form>
    <div class="cards" id="apartments"></div>
  </div>
</section>

<section class="projects">
  <div class="container">
    <h2>Все жилые комплексы</h2>
    <div class="projects__grid">{projects_cards_html()}</div>
  </div>
</section>

{CTA_BLOCK}
"""

# ============================================================
# PROJECT DETAIL PAGES
# ============================================================
def project_detail_body(p):
    gallery_imgs = "".join(f'<div class="gallery__item" style="background-image:url(\'{img}\')"></div>' for img in p['gallery'])
    features = "".join(f'<li>{f}</li>' for f in p['features'])
    return f"""
<section class="project-hero">
  <div class="project-hero__bg" style="background-image:url('{p['hero']}')"></div>
  <div class="project-hero__overlay"></div>
  <div class="container project-hero__content">
    <nav class="breadcrumbs breadcrumbs--light"><a href="index.html">Главная</a> · <a href="projects.html">ЖК</a> · <span>{p['name']}</span></nav>
    <span class="badge">{p['tag']}</span>
    <h1>ЖК «{p['name']}»</h1>
    <p class="lead">{p['short']}</p>
    <div class="project-hero__meta">
      <div><small>Цена от</small><strong>{p['price_from']}</strong></div>
      <div><small>Сдача</small><strong>{p['deadline']}</strong></div>
      <div><small>Класс</small><strong>{p['class']}</strong></div>
      <div><small>Квартир</small><strong>{p['apartments']}</strong></div>
    </div>
    <div class="hero__actions">
      <a href="#apartments" class="btn btn--primary btn--lg">Выбрать квартиру</a>
      <button class="btn btn--ghost btn--lg" data-open="callback">Запросить презентацию</button>
    </div>
  </div>
</section>

<section class="specs">
  <div class="container">
    <h2>О&nbsp;проекте</h2>
    <div class="specs__grid">
      <div class="specs__text">
        <p>{p['description']}</p>
        <ul class="ticks">{features}</ul>
      </div>
      <div class="specs__table">
        <dl>
          <dt>Адрес</dt><dd>{p['address']}</dd>
          <dt>Метро / транспорт</dt><dd>{p['metro']}</dd>
          <dt>Срок сдачи</dt><dd>{p['deadline']}</dd>
          <dt>Класс жилья</dt><dd>{p['class']}</dd>
          <dt>Технология</dt><dd>{p['tech']}</dd>
          <dt>Этажность</dt><dd>{p['floors']}</dd>
          <dt>Всего квартир</dt><dd>{p['apartments']}</dd>
          <dt>Паркинг</dt><dd>{p['parking']}</dd>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="gallery-section">
  <div class="container">
    <h2>Галерея</h2>
    <div class="gallery">{gallery_imgs}</div>
  </div>
</section>

<section class="search" id="apartments">
  <div class="container">
    <h2>Квартиры в&nbsp;ЖК «{p['name']}»</h2>
    <form class="filter" onsubmit="event.preventDefault(); applyFilter();">
      <label><span>Комнат</span><select id="f-rooms"><option value="">Любое</option><option>Студия</option><option>1</option><option>2</option><option>3</option><option>4+</option></select></label>
      <label><span>Цена, ₽</span><select id="f-price"><option value="">Любая</option><option value="6">до 6 млн</option><option value="10">до 10 млн</option><option value="15">до 15 млн</option><option value="100">от 15 млн</option></select></label>
      <label><span>Срок сдачи</span><select id="f-term"><option value="">Любой</option><option>2026</option><option>2027</option><option>2028</option></select></label>
      <input type="hidden" id="f-project" value="{p['name']}">
      <button class="btn btn--primary" type="submit">Показать <span id="count">0</span></button>
    </form>
    <div class="cards" id="apartments-list"></div>
  </div>
</section>

{CTA_BLOCK}
"""

# ============================================================
# ABOUT
# ============================================================
ABOUT_BODY = """
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>О компании</span></nav>
    <h1>О&nbsp;компании</h1>
    <p class="lead">12&nbsp;лет строим жильё в&nbsp;Москве и&nbsp;Подмосковье. Сдали 23&nbsp;дома для&nbsp;8&nbsp;400&nbsp;семей.</p>
  </div>
</section>

<section class="about-story">
  <div class="container">
    <div class="specs__grid">
      <div class="specs__text">
        <h2>Наша история</h2>
        <p>Компания «Клековкин-Строй» основана в&nbsp;2014&nbsp;году группой инвесторов и&nbsp;строителей с&nbsp;опытом возведения жилой и&nbsp;коммерческой недвижимости&nbsp;в&nbsp;России&nbsp;более 20&nbsp;лет.</p>
        <p>Первый проект&nbsp;— ЖК «Яблоневый Сад»&nbsp;— сдан в&nbsp;2017 году, на&nbsp;3&nbsp;месяца раньше срока. С&nbsp;тех пор мы&nbsp;ни&nbsp;разу не&nbsp;срывали заявленные сроки&nbsp;сдачи&nbsp;без веских причин.</p>
        <p>Сегодня у&nbsp;компании одновременно в&nbsp;работе 6&nbsp;жилых комплексов общей площадью более 820&nbsp;тыс.&nbsp;м² и&nbsp;собственная управляющая компания.</p>
      </div>
      <div class="about-image" style="background-image:url('https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80')"></div>
    </div>
  </div>
</section>

<section class="numbers">
  <div class="container">
    <h2>Цифры компании</h2>
    <div class="numbers__grid">
      <div><strong>12</strong><span>лет на рынке</span></div>
      <div><strong>23</strong><span>сданных дома</span></div>
      <div><strong>820 000 м²</strong><span>в&nbsp;строительстве</span></div>
      <div><strong>8 400+</strong><span>семей переехало</span></div>
      <div><strong>97%</strong><span>объектов без просрочек</span></div>
      <div><strong>20</strong><span>банков-партнёров</span></div>
    </div>
  </div>
</section>

<section class="team">
  <div class="container">
    <h2>Команда</h2>
    <div class="team__grid">
      <article class="member">
        <div class="member__photo" style="background-image:url('https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&w=600&q=80')"></div>
        <h4>Алексей Клековкин</h4><span class="role">Генеральный директор</span>
        <p>Основатель компании. 24&nbsp;года в&nbsp;строительстве, бывший главный инженер «Мосстройпроект».</p>
      </article>
      <article class="member">
        <div class="member__photo" style="background-image:url('https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80')"></div>
        <h4>Мария Орешникова</h4><span class="role">Финансовый директор</span>
        <p>15&nbsp;лет в&nbsp;девелопменте. Отвечает за&nbsp;эскроу-сделки и&nbsp;работу с&nbsp;банками-партнёрами.</p>
      </article>
      <article class="member">
        <div class="member__photo" style="background-image:url('https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=600&q=80')"></div>
        <h4>Дмитрий Ветров</h4><span class="role">Директор по&nbsp;строительству</span>
        <p>Руководит стройплощадками. Автор патента на&nbsp;монолитную технологию «Теплый шов».</p>
      </article>
      <article class="member">
        <div class="member__photo" style="background-image:url('https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=600&q=80')"></div>
        <h4>Елена Савина</h4><span class="role">Директор по&nbsp;продажам</span>
        <p>Отвечает за&nbsp;клиентский сервис и&nbsp;работу с&nbsp;ипотечными программами банков.</p>
      </article>
    </div>
  </div>
</section>

<section class="timeline-section">
  <div class="container">
    <h2>Ключевые события</h2>
    <ol class="timeline">
      <li><strong>2014</strong><p>Основание компании. Получение лицензии СРО.</p></li>
      <li><strong>2017</strong><p>Сдан первый ЖК «Яблоневый Сад», I&nbsp;очередь.</p></li>
      <li><strong>2019</strong><p>Переход на&nbsp;эскроу-счета по&nbsp;214-ФЗ.</p></li>
      <li><strong>2021</strong><p>Запуск собственной управляющей компании «КС-Сервис».</p></li>
      <li><strong>2023</strong><p>Старт 3&nbsp;новых проектов общей площадью 380&nbsp;тыс.&nbsp;м².</p></li>
      <li><strong>2025</strong><p>Премия «Девелопер&nbsp;года» (Московская область).</p></li>
      <li><strong>2026</strong><p>Старт продаж в&nbsp;3-й очереди ЖК «Парк Северный».</p></li>
    </ol>
  </div>
</section>

<section class="docs" id="docs">
  <div class="container">
    <h2>Документы</h2>
    <p class="section-sub">Раскрываем всю информацию в&nbsp;соответствии с&nbsp;214-ФЗ</p>
    <ul class="docs__list">
      <li><a href="#">Проектные декларации всех ЖК (PDF)</a></li>
      <li><a href="#">Свидетельство СРО</a></li>
      <li><a href="#">Разрешения на&nbsp;строительство</a></li>
      <li><a href="#">Договор долевого участия (образец)</a></li>
      <li><a href="#">Устав компании</a></li>
      <li><a href="#">Реквизиты</a></li>
    </ul>
  </div>
</section>
""" + CTA_BLOCK

# ============================================================
# MORTGAGE
# ============================================================
MORTGAGE_BODY = """
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>Ипотека</span></nav>
    <h1>Ипотека на&nbsp;квартиры</h1>
    <p class="lead">20&nbsp;банков-партнёров, ставки от&nbsp;5%, решение за&nbsp;1&nbsp;день. Одобрение онлайн без&nbsp;визита в&nbsp;офис банка.</p>
  </div>
</section>

<section class="mortgage" id="mortgage-calc">
  <div class="container mortgage__inner">
    <div class="mortgage__text">
      <h2>Калькулятор платежа</h2>
      <p>Передвиньте ползунки&nbsp;— увидите ежемесячный платёж по&nbsp;аннуитетной схеме. После расчёта мы&nbsp;отправим заявку сразу в&nbsp;несколько банков.</p>
      <ul class="ticks">
        <li>Решение банка — 1 рабочий день</li>
        <li>Одобрение онлайн</li>
        <li>Досрочное погашение без&nbsp;штрафов</li>
        <li>Минимум документов</li>
      </ul>
    </div>
    <form class="calc" onsubmit="event.preventDefault(); calcMortgage();">
      <label><span>Стоимость квартиры</span><input type="range" min="3000000" max="25000000" step="100000" value="8000000" id="m-price"><output id="m-price-out">8 000 000 ₽</output></label>
      <label><span>Первоначальный взнос</span><input type="range" min="0" max="10000000" step="100000" value="1500000" id="m-down"><output id="m-down-out">1 500 000 ₽</output></label>
      <label><span>Срок, лет</span><input type="range" min="5" max="30" step="1" value="20" id="m-term"><output id="m-term-out">20 лет</output></label>
      <label><span>Ставка, %</span><input type="range" min="4" max="18" step="0.1" value="6" id="m-rate"><output id="m-rate-out">6%</output></label>
      <div class="calc__result">
        <div><small>Ежемесячный платёж</small><strong id="m-monthly">—</strong></div>
        <div><small>Переплата</small><strong id="m-over">—</strong></div>
      </div>
      <button class="btn btn--primary btn--lg" type="submit" data-open="callback">Отправить в&nbsp;банки</button>
    </form>
  </div>
</section>

<section class="programs" id="programs">
  <div class="container">
    <h2>Программы ипотеки</h2>
    <div class="programs__grid">
      <article class="program">
        <div class="program__rate">5%</div>
        <h3>IT-ипотека</h3>
        <p>Для сотрудников аккредитованных IT-компаний. До&nbsp;18&nbsp;млн&nbsp;₽ (регионы) и&nbsp;до&nbsp;30&nbsp;млн&nbsp;₽ (Москва).</p>
        <ul class="ticks"><li>Первый взнос от&nbsp;20%</li><li>Срок до&nbsp;30&nbsp;лет</li><li>Справка о&nbsp;зарплате не&nbsp;нужна</li></ul>
      </article>
      <article class="program">
        <div class="program__rate">6%</div>
        <h3>Семейная ипотека</h3>
        <p>Для семей с&nbsp;детьми, родившимися с&nbsp;2018&nbsp;года или&nbsp;с&nbsp;ребёнком-инвалидом.</p>
        <ul class="ticks"><li>До&nbsp;12 млн&nbsp;₽ (Москва)</li><li>Первый взнос от&nbsp;20%</li><li>Можно совмещать с&nbsp;маткапиталом</li></ul>
      </article>
      <article class="program">
        <div class="program__rate">8%</div>
        <h3>Господдержка</h3>
        <p>Стандартная льготная программа на&nbsp;новостройки для всех граждан РФ.</p>
        <ul class="ticks"><li>До&nbsp;12 млн&nbsp;₽ (Москва)</li><li>Первый взнос от&nbsp;20%</li><li>Срок до&nbsp;30&nbsp;лет</li></ul>
      </article>
      <article class="program">
        <div class="program__rate">11,5%</div>
        <h3>Стандартная ипотека</h3>
        <p>Классическая ипотека на&nbsp;квартиру от&nbsp;застройщика без&nbsp;ограничений по&nbsp;сумме.</p>
        <ul class="ticks"><li>Без&nbsp;лимита суммы</li><li>Первый взнос от&nbsp;15%</li><li>Срок до&nbsp;30&nbsp;лет</li></ul>
      </article>
    </div>
  </div>
</section>

<section class="banks">
  <div class="container">
    <h2>Банки-партнёры</h2>
    <p class="section-sub">С&nbsp;нами работают крупнейшие банки России</p>
    <div class="banks__grid">
      <div class="bank">Сбер</div>
      <div class="bank">ВТБ</div>
      <div class="bank">Альфа-Банк</div>
      <div class="bank">Газпромбанк</div>
      <div class="bank">Россельхозбанк</div>
      <div class="bank">Открытие</div>
      <div class="bank">Райффайзен</div>
      <div class="bank">Промсвязьбанк</div>
      <div class="bank">Уралсиб</div>
      <div class="bank">Ак&nbsp;Барс</div>
      <div class="bank">Совкомбанк</div>
      <div class="bank">Росбанк</div>
    </div>
  </div>
</section>

<section class="extras" id="tradein">
  <div class="container">
    <h2>Другие способы покупки</h2>
    <div class="extras__grid">
      <article class="extra">
        <h3>Трейд-ин</h3>
        <p>Засчитаем стоимость вашей старой квартиры в&nbsp;счёт новой. Оценка бесплатно, сделка&nbsp;— за&nbsp;1–2 недели.</p>
      </article>
      <article class="extra" id="installment">
        <h3>Рассрочка от&nbsp;застройщика</h3>
        <p>Первый взнос 30%, остаток частями до&nbsp;момента сдачи дома. Без&nbsp;процентов.</p>
      </article>
      <article class="extra" id="matkap">
        <h3>Материнский капитал</h3>
        <p>Можно использовать как&nbsp;первоначальный взнос или&nbsp;направить на&nbsp;досрочное погашение.</p>
      </article>
      <article class="extra">
        <h3>Субсидированная ставка</h3>
        <p>Совместная акция с&nbsp;банками: первый год&nbsp;— фиксированная ставка 1,5%. За&nbsp;счёт застройщика.</p>
      </article>
    </div>
  </div>
</section>

<section class="faq">
  <div class="container">
    <h2>Частые вопросы</h2>
    <div class="faq__list">
      <details class="faq__item"><summary>Какие документы нужны для подачи заявки?</summary><p>Паспорт, СНИЛС, справка 2-НДФЛ или по&nbsp;форме банка за&nbsp;6&nbsp;месяцев, копия трудовой. Для IT-ипотеки&nbsp;— дополнительно аккредитация работодателя.</p></details>
      <details class="faq__item"><summary>Можно ли совместить несколько программ?</summary><p>Да. Например, семейную ипотеку + материнский капитал как&nbsp;первоначальный взнос.</p></details>
      <details class="faq__item"><summary>Сколько времени рассматривается заявка?</summary><p>От&nbsp;15&nbsp;минут (предварительное решение) до&nbsp;1&nbsp;рабочего дня (окончательное одобрение).</p></details>
      <details class="faq__item"><summary>Что такое эскроу-счёт?</summary><p>Ваши деньги лежат в&nbsp;банке до&nbsp;сдачи дома. Если застройщик не&nbsp;выполнит обязательства&nbsp;— банк вернёт средства.</p></details>
      <details class="faq__item"><summary>Можно ли погашать ипотеку досрочно?</summary><p>Да, без&nbsp;штрафов и&nbsp;ограничений в&nbsp;любой момент.</p></details>
    </div>
  </div>
</section>
""" + CTA_BLOCK

# ============================================================
# NEWS
# ============================================================
NEWS = [
    {"slug":"news-1", "date":"12 апреля 2026", "title":"Начались продажи в 3-й очереди ЖК «Парк Северный»", "img":"https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=1600&q=80", "lead":"В продаже 280 квартир — от студий 24 м² до 4-комнатных евроформата 112 м². Минимальная цена — 5,9 млн ₽.",
     "body":"""<p>12 апреля 2026&nbsp;года стартовали продажи квартир в&nbsp;третьей очереди жилого комплекса «Парк Северный». Новый корпус&nbsp;— это 22-этажный монолитный дом на&nbsp;280 квартир.</p>
<h3>Что в&nbsp;продаже</h3>
<p>Покупателям предложены варианты от&nbsp;студий 24&nbsp;м² до&nbsp;4-комнатных квартир-евроформата 112&nbsp;м². Минимальная стартовая цена&nbsp;— 5,9&nbsp;млн&nbsp;₽. На&nbsp;старте продаж действует скидка 5% на&nbsp;все квартиры до&nbsp;1&nbsp;мая.</p>
<h3>Сроки сдачи</h3>
<p>Дом планируется сдать в&nbsp;IV&nbsp;квартале 2027&nbsp;года. Отделка&nbsp;— white-box, с&nbsp;возможностью заказать отделку «под&nbsp;ключ» за&nbsp;доплату 8&nbsp;500&nbsp;₽/м².</p>
<p>Квартиры оснащены системой smart-дома, приточной вентиляцией и&nbsp;шумозащитными окнами. В&nbsp;цоколе&nbsp;— колясочные и&nbsp;кладовые.</p>"""},
    {"slug":"news-2", "date":"3 апреля 2026", "title":"Снижение ставки по семейной ипотеке до 5,7%", "img":"https://images.unsplash.com/photo-1460472178825-e5240623afd5?auto=format&fit=crop&w=1600&q=80", "lead":"Новое совместное предложение с банком-партнёром действует до 31 мая. Первый взнос — от 20%.",
     "body":"""<p>С&nbsp;3&nbsp;апреля наш банк-партнёр Сбер запустил сниженную ставку 5,7% по&nbsp;семейной ипотеке на&nbsp;квартиры в&nbsp;жилых комплексах Клековкин-Строй.</p>
<h3>Условия</h3>
<ul class="ticks"><li>Ставка 5,7% на&nbsp;весь срок</li><li>Первый взнос от&nbsp;20%</li><li>Сумма до&nbsp;12&nbsp;млн&nbsp;₽</li><li>Срок до&nbsp;30&nbsp;лет</li></ul>
<p>Предложение действует при&nbsp;подаче заявки до&nbsp;31&nbsp;мая 2026&nbsp;года. Применяется ко&nbsp;всем квартирам в&nbsp;6&nbsp;наших ЖК.</p>
<p>Семейная ипотека доступна семьям с&nbsp;детьми, родившимися с&nbsp;2018&nbsp;года, а&nbsp;также семьям с&nbsp;ребёнком-инвалидом.</p>"""},
    {"slug":"news-3", "date":"28 марта 2026", "title":"Сдан дом №2 в ЖК «Green Park»", "img":"https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=1600&q=80", "lead":"270 семей получают ключи от новых квартир. Благоустройство двора и детской площадки завершено.",
     "body":"""<p>28 марта состоялась торжественная выдача ключей в&nbsp;доме №2 ЖК «Green Park». 270 семей переезжают в&nbsp;новые квартиры.</p>
<h3>Что готово</h3>
<p>Завершены работы по&nbsp;благоустройству двора: высажены 120&nbsp;деревьев, обустроены две детские и&nbsp;одна спортивная площадка, проложены велодорожки.</p>
<p>Открылись первые коммерческие помещения: кофейня, продуктовый супермаркет, пункт выдачи заказов и&nbsp;аптека.</p>
<p>Дом №3 и&nbsp;№4 планируются к&nbsp;сдаче в&nbsp;октябре 2026&nbsp;года.</p>"""},
    {"slug":"news-4", "date":"18 марта 2026", "title":"Закладка первого камня в ЖК «Солнечный Берег»", "img":"https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1600&q=80", "lead":"На площадке в Красногорске прошла торжественная церемония. Общая площадь проекта — 180 тыс. м².",
     "body":"""<p>18 марта на&nbsp;площадке в&nbsp;Красногорске прошла церемония закладки первого камня нового ЖК «Солнечный Берег».</p>
<p>Проект включает 12&nbsp;монолитных домов, собственный парк площадью 6&nbsp;га, школу на&nbsp;1&nbsp;250&nbsp;мест и&nbsp;два детских сада.</p>
<h3>Старт продаж</h3>
<p>Продажи квартир откроются в&nbsp;мае 2026&nbsp;года. Стартовая цена&nbsp;— от&nbsp;6,4&nbsp;млн&nbsp;₽. Сдача&nbsp;— II&nbsp;квартал 2028&nbsp;года.</p>"""},
    {"slug":"news-5", "date":"2 марта 2026", "title":"Клековкин-Строй получил премию «Девелопер года»", "img":"https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=1600&q=80", "lead":"На церемонии Московской областной премии компания получила главный приз в категории «Комфорт-класс».",
     "body":"""<p>Мы&nbsp;рады сообщить: Клековкин-Строй получил премию «Девелопер года» Московской области в&nbsp;категории «Жилая недвижимость комфорт-класса».</p>
<p>Жюри отметило проект «Парк Северный» за&nbsp;качество архитектуры, благоустройство и&nbsp;соблюдение сроков сдачи.</p>
<p>Спасибо всем, кто&nbsp;голосовал за&nbsp;нас, и&nbsp;особенно&nbsp;— нашим покупателям. Это ваша победа.</p>"""},
    {"slug":"news-6", "date":"15 февраля 2026", "title":"Открыт офис продаж на территории ЖК «Парк Северный»", "img":"https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1600&q=80", "lead":"Теперь выбрать квартиру и подписать ДДУ можно прямо на строительной площадке.",
     "body":"""<p>На&nbsp;территории ЖК «Парк Северный» открылся наш новый офис продаж. Теперь вы&nbsp;можете посмотреть на&nbsp;будущий двор, корпуса и&nbsp;окружение&nbsp;— и&nbsp;сразу подписать договор.</p>
<h3>Что в&nbsp;офисе</h3>
<ul class="ticks"><li>Шоу-рум планировок 1:1</li><li>3D-макет квартала</li><li>VR-тур по&nbsp;будущим квартирам</li><li>Представители 4&nbsp;банков-партнёров</li></ul>
<p>Адрес: г. Москва, ул. Параллельная, 12. Работаем ежедневно с&nbsp;10:00 до&nbsp;20:00.</p>"""},
]

def news_card(n, path_prefix=""):
    return f"""
      <article class="news-card">
        <a href="{path_prefix}{n['slug']}.html" class="news-card__img" style="background-image:url('{n['img']}')"></a>
        <div class="news-card__body">
          <time>{n['date']}</time>
          <h4><a href="{path_prefix}{n['slug']}.html" class="linkless">{n['title']}</a></h4>
          <p>{n['lead']}</p>
        </div>
      </article>"""

NEWS_BODY = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>Новости</span></nav>
    <h1>Новости компании</h1>
    <p class="lead">Старты продаж, сдача домов, изменения по&nbsp;ипотеке и&nbsp;другие новости.</p>
  </div>
</section>

<section class="news">
  <div class="container">
    <div class="news__grid">{''.join(news_card(n) for n in NEWS)}</div>
  </div>
</section>

{CTA_BLOCK}
"""

def news_detail_body(n, idx):
    related = [x for i, x in enumerate(NEWS) if i != idx][:3]
    related_html = "".join(news_card(r) for r in related)
    return f"""
<section class="article-hero">
  <div class="article-hero__bg" style="background-image:url('{n['img']}')"></div>
  <div class="article-hero__overlay"></div>
  <div class="container article-hero__content">
    <nav class="breadcrumbs breadcrumbs--light"><a href="index.html">Главная</a> · <a href="news.html">Новости</a> · <span>{n['date']}</span></nav>
    <time>{n['date']}</time>
    <h1>{n['title']}</h1>
  </div>
</section>

<section class="article">
  <div class="container article__inner">
    <article class="article__body">
      <p class="lead">{n['lead']}</p>
      {n['body']}
    </article>
  </div>
</section>

<section class="news">
  <div class="container">
    <div class="section-head"><h2>Другие новости</h2><a href="news.html" class="section-head__link">Все новости →</a></div>
    <div class="news__grid">{related_html}</div>
  </div>
</section>

{CTA_BLOCK}
"""

# ============================================================
# CONTACTS
# ============================================================
CONTACTS_BODY = """
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>Контакты</span></nav>
    <h1>Контакты</h1>
    <p class="lead">Свяжитесь любым удобным способом. Работаем 7 дней в&nbsp;неделю.</p>
  </div>
</section>

<section class="contacts-section">
  <div class="container">
    <div class="contacts-grid">
      <div class="contact-card">
        <h3>Центральный офис</h3>
        <p><b>Адрес:</b> г. Москва, Пресненская наб., 12, 18&nbsp;этаж</p>
        <p><b>Телефон:</b> <a href="tel:+74951234567">+7 (495) 123-45-67</a></p>
        <p><b>Email:</b> <a href="mailto:info@klekovkin-stroy.example">info@klekovkin-stroy.example</a></p>
        <p><b>Режим:</b> пн–пт 9:00–20:00, сб–вс 10:00–18:00</p>
      </div>
      <div class="contact-card">
        <h3>Отдел продаж</h3>
        <p><b>Телефон:</b> <a href="tel:+74951234568">+7 (495) 123-45-68</a></p>
        <p><b>Email:</b> <a href="mailto:sales@klekovkin-stroy.example">sales@klekovkin-stroy.example</a></p>
        <p><b>Telegram:</b> <a href="#">@klekovkin_sales</a></p>
        <p><b>WhatsApp:</b> <a href="#">+7 (985) 123-45-67</a></p>
      </div>
      <div class="contact-card">
        <h3>Ипотечный центр</h3>
        <p><b>Телефон:</b> <a href="tel:+74951234569">+7 (495) 123-45-69</a></p>
        <p><b>Email:</b> <a href="mailto:mortgage@klekovkin-stroy.example">mortgage@klekovkin-stroy.example</a></p>
        <p>Одобрение за&nbsp;1 рабочий день. 20&nbsp;банков-партнёров.</p>
      </div>
      <div class="contact-card">
        <h3>Пресс-служба</h3>
        <p><b>Email:</b> <a href="mailto:press@klekovkin-stroy.example">press@klekovkin-stroy.example</a></p>
        <p><b>Telegram:</b> <a href="#">@klekovkin_press</a></p>
        <p>Запросы&nbsp;на&nbsp;комментарии&nbsp;— с&nbsp;пометкой издания и&nbsp;темой.</p>
      </div>
    </div>
  </div>
</section>

<section class="offices">
  <div class="container">
    <h2>Офисы продаж на&nbsp;объектах</h2>
    <div class="offices__grid">
      <div class="office"><h4>ЖК «Парк Северный»</h4><p>ул. Параллельная, 12<br>ежедневно 10:00–20:00</p></div>
      <div class="office"><h4>ЖК «Речной Квартал»</h4><p>Нагатинская наб., 22<br>ежедневно 10:00–20:00</p></div>
      <div class="office"><h4>ЖК «Green Park»</h4><p>ул. Парковая, 8<br>ежедневно 10:00–20:00</p></div>
      <div class="office"><h4>ЖК «Яблоневый Сад»</h4><p>Балашиха, мкр. Яблоневый Сад<br>пн–сб 10:00–19:00</p></div>
      <div class="office"><h4>ЖК «Солнечный Берег»</h4><p>Красногорск, ул. Солнечная, 1<br>пн–сб 10:00–19:00</p></div>
      <div class="office"><h4>ЖК «Высота Центр»</h4><p>Пресненская наб., 12<br>ежедневно 10:00–20:00</p></div>
    </div>
  </div>
</section>

<section class="map">
  <div class="container">
    <h2>Центральный офис на&nbsp;карте</h2>
    <div class="map__box">
      <iframe src="https://www.openstreetmap.org/export/embed.html?bbox=37.533%2C55.745%2C37.549%2C55.753&layer=mapnik" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Карта офиса"></iframe>
    </div>
  </div>
</section>
""" + CTA_BLOCK

# ============================================================
# PRIVACY
# ============================================================
PRIVACY_BODY = """
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs"><a href="index.html">Главная</a> · <span>Политика конфиденциальности</span></nav>
    <h1>Политика конфиденциальности</h1>
    <p class="lead">Условия обработки персональных данных посетителей сайта klekovkin-stroy.example.</p>
  </div>
</section>

<section class="legal">
  <div class="container legal__inner">
    <h2>1. Общие положения</h2>
    <p>Настоящая Политика определяет порядок обработки персональных данных ООО&nbsp;«Клековкин-Строй» (далее&nbsp;— Оператор) и&nbsp;меры по&nbsp;обеспечению безопасности персональных данных.</p>
    <p>Оператор ставит своей важнейшей целью соблюдение прав и&nbsp;свобод человека и&nbsp;гражданина при&nbsp;обработке его&nbsp;персональных данных.</p>

    <h2>2. Основные понятия</h2>
    <p><b>Персональные данные</b> — любая информация, относящаяся прямо или&nbsp;косвенно к&nbsp;определённому физическому лицу.</p>
    <p><b>Обработка</b> — любое действие с&nbsp;персональными данными: сбор, запись, систематизация, хранение, использование, передача, удаление.</p>

    <h2>3. Какие данные мы собираем</h2>
    <ul class="ticks">
      <li>Имя, телефон, email — при&nbsp;отправке заявки через формы</li>
      <li>Cookies и&nbsp;IP-адрес — для&nbsp;аналитики посещаемости</li>
      <li>Данные браузера и&nbsp;устройства&nbsp;— для&nbsp;технической работы сайта</li>
    </ul>

    <h2>4. Цели обработки</h2>
    <ul class="ticks">
      <li>Связь с&nbsp;пользователем по&nbsp;его заявке</li>
      <li>Консультации по&nbsp;квартирам и&nbsp;ипотеке</li>
      <li>Рассылка новостей (при&nbsp;явном согласии)</li>
      <li>Улучшение работы сайта на&nbsp;основе обезличенной статистики</li>
    </ul>

    <h2>5. Правовое основание</h2>
    <p>Обработка данных осуществляется на&nbsp;основании ФЗ&nbsp;№&nbsp;152-ФЗ «О&nbsp;персональных данных», ФЗ&nbsp;№&nbsp;149-ФЗ «Об&nbsp;информации...» и&nbsp;согласия пользователя, выраженного отправкой формы.</p>

    <h2>6. Передача данных третьим лицам</h2>
    <p>Оператор не&nbsp;передаёт персональные данные третьим лицам, за&nbsp;исключением банков-партнёров (по&nbsp;явной заявке пользователя на&nbsp;ипотеку) и&nbsp;государственных органов по&nbsp;законному требованию.</p>

    <h2>7. Хранение</h2>
    <p>Срок хранения&nbsp;— до&nbsp;отзыва согласия пользователем, но&nbsp;не&nbsp;более 3&nbsp;лет с&nbsp;момента последнего взаимодействия.</p>

    <h2>8. Ваши права</h2>
    <p>Вы имеете право:</p>
    <ul class="ticks">
      <li>Запросить информацию об&nbsp;обработке своих данных</li>
      <li>Требовать их&nbsp;уточнения или&nbsp;удаления</li>
      <li>Отозвать согласие в&nbsp;любой момент</li>
      <li>Обратиться в&nbsp;Роскомнадзор в&nbsp;случае нарушения ваших прав</li>
    </ul>

    <h2>9. Контакты</h2>
    <p>По&nbsp;вопросам обработки персональных данных обращайтесь: <a href="mailto:privacy@klekovkin-stroy.example">privacy@klekovkin-stroy.example</a></p>

    <p class="muted small" style="margin-top:28px">Последнее обновление: 20 апреля 2026&nbsp;г.<br>Документ является примером и&nbsp;используется на&nbsp;демо-сайте.</p>
  </div>
</section>
"""

# ============================================================
# BUILD
# ============================================================
page("index.html", "Клековкин-Строй — Квартиры в новостройках от застройщика",
     "Клековкин-Строй — продажа квартир в новостройках. 6 ЖК, ипотека от 5%, трейд-ин, эскроу-счета.",
     HOME_BODY, active="index.html")

page("projects.html", "Жилые комплексы — Клековкин-Строй",
     "6 жилых комплексов от застройщика Клековкин-Строй. Полный каталог квартир с фильтром.",
     PROJECTS_BODY, active="projects.html")

page("about.html", "О компании — Клековкин-Строй",
     "Клековкин-Строй — 12 лет на рынке, 23 сданных дома, 8400+ семей. Команда, история, документы.",
     ABOUT_BODY, active="about.html")

page("mortgage.html", "Ипотека и способы покупки — Клековкин-Строй",
     "Ипотека от 5%, 20 банков-партнёров, трейд-ин, рассрочка, материнский капитал. Калькулятор платежа онлайн.",
     MORTGAGE_BODY, active="mortgage.html")

page("news.html", "Новости компании — Клековкин-Строй",
     "Старт продаж, сдача домов, изменения по ипотеке и другие новости застройщика Клековкин-Строй.",
     NEWS_BODY, active="news.html")

page("contacts.html", "Контакты — Клековкин-Строй",
     "Центральный офис, отдел продаж, ипотечный центр. Офисы продаж на всех объектах.",
     CONTACTS_BODY, active="contacts.html")

page("privacy.html", "Политика конфиденциальности — Клековкин-Строй",
     "Условия обработки персональных данных посетителей сайта klekovkin-stroy.",
     PRIVACY_BODY)

for p in PROJECTS:
    page(f"{p['slug']}.html",
         f"ЖК «{p['name']}» — Клековкин-Строй",
         f"Жилой комплекс «{p['name']}» от застройщика Клековкин-Строй. Цена от {p['price_from']}. {p['short'].replace('&nbsp;',' ')}",
         project_detail_body(p), active="projects.html")

for idx, n in enumerate(NEWS):
    page(f"{n['slug']}.html",
         f"{n['title']} — Клековкин-Строй",
         n['lead'],
         news_detail_body(n, idx), active="news.html")

print("\nDone. Built multi-page site.")
