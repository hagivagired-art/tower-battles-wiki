import random
import streamlit as st

st.set_page_config(
    page_title="Tower Battles Wiki",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

THEMES = {
    "🌸 Лавандовая (Светлая)": {
        "base": "light",
        "primaryColor": "#7c3aed",
        "backgroundColor": "#f8f7fc",
        "secondaryBackgroundColor": "#ede9fe",
        "textColor": "#1e1b4b",
    },
    "🔮 Неоново-фиолетовая (Тёмная)": {
        "base": "dark",
        "primaryColor": "#ec4899",
        "backgroundColor": "#0b0716",
        "secondaryBackgroundColor": "#16102b",
        "textColor": "#f3e8ff",
    },
    "⚔️ Золотая классика TB (Тёмная)": {
        "base": "dark",
        "primaryColor": "#f59e0b",
        "backgroundColor": "#0f172a",
        "secondaryBackgroundColor": "#1e293b",
        "textColor": "#f8fafc",
    },
}

if "ui_theme" not in st.session_state:
    st.session_state.ui_theme = "🌸 Лавандовая (Светлая)"
if "active_section" not in st.session_state:
    st.session_state.active_section = "🏰 Каталог башен (Towers)"
if "random_deck" not in st.session_state:
    st.session_state.random_deck = list()

TOWERS = [
    {"Название": "Scout (Скаут)", "Магазин (CR)": 0, "В бою ($)": 300, "Рейтинг": 5, "Тир": "C", "Тип атаки": "Single", "Дальность": "Средний", "Установка": "Земля", "Совет": "На 3-м уровне видит Hidden. Бесплатный стартовый юнит.", "Роль": "Стартовый стрелок"},
    {"Название": "Fragger (Разрывник)", "Магазин (CR)": 100, "В бою ($)": 350, "Рейтинг": 5, "Тир": "C", "Тип атаки": "Splash", "Дальность": "Средний", "Установка": "Земля", "Совет": "Хорош против толп слабых зомби на первых волнах.", "Роль": "Гранатчик со сплеш-уроном"},
    {"Название": "Sniper (Снайпер)", "Магазин (CR)": 100, "В бою ($)": 400, "Рейтинг": 6, "Тир": "B", "Тип атаки": "Single", "Дальность": "Очень далеко", "Установка": "Клифф", "Совет": "Ставь на клиффы — видит Hidden с 1-го уровня.", "Роль": "Дальний урон с клиффов"},
    {"Название": "Shotgunner (Шотганнер)", "Магазин (CR)": 300, "В бою ($)": 350, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Spread/Multiple", "Дальность": "Короткий", "Установка": "Земля", "Совет": "Ставь на поворотах трассы для максимального урона дробью.", "Роль": "Дробовик для ближнего боя"},
    {"Название": "Cryo-Gunner (Ледяной стрелок)", "Магазин (CR)": 400, "В бою ($)": 300, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Splash", "Дальность": "Средний", "Установка": "Земля", "Совет": "Замедляет быстрых Speedy, Lightning и боссов.", "Роль": "Заморозка и замедление толпы"},
    {"Название": "Farm (Ферма)", "Магазин (CR)": 500, "В бою ($)": 300, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Support", "Дальность": "Нет", "Установка": "Земля", "Совет": "Обязательна в каждой колоде: до $2,500 за волну на L5 (макс. 8 шт.).", "Роль": "Главный источник денег (S+ мета)"},
    {"Название": "Soldier (Солдат)", "Магазин (CR)": 500, "В бою ($)": 400, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Single", "Дальность": "Средний", "Установка": "Земля", "Совет": "Надёжный автоматчик для волн 1–12.", "Роль": "Стрельба очередями"},
    {"Название": "Tuber (Клубень)", "Магазин (CR)": 800, "В бою ($)": 800, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Splash", "Дальность": "Средний", "Установка": "Земля", "Совет": "Хорошо чистит толпы и скелетов Некроманта.", "Роль": "Ракетный сплеш-урон"},
    {"Название": "Mortar (Мортира)", "Магазин (CR)": 800, "В бою ($)": 800, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Splash", "Дальность": "Очень далеко", "Установка": "Клифф", "Совет": "Ставится на 3-й волне за $800 на клифф и разносит толпы.", "Роль": "Огромный радиус взрыва с клиффа"},
    {"Название": "Patrol (Патруль)", "Магазин (CR)": 800, "В бою ($)": 400, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Spawner", "Дальность": "Средний", "Установка": "Земля", "Совет": "Джипы таранят ранние волны, а на L5 выезжает броневик.", "Роль": "Спавн джипов и бронемашин"},
    {"Название": "Enforcer (Принудитель)", "Магазин (CR)": 800, "В бою ($)": 350, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Single", "Дальность": "Очень короткий", "Установка": "Земля", "Совет": "Топовый начальный деф за $350 + вызов броневика S.W.A.T.", "Роль": "Высокий урон вблизи + S.W.A.T. Van"},
    {"Название": "Barracks (Бараки)", "Магазин (CR)": 1000, "В бою ($)": 750, "Рейтинг": 6, "Тир": "B", "Тип атаки": "Spawner", "Дальность": "Средний", "Установка": "Земля", "Совет": "Пехота перехватывает зомби прямо на дороге.", "Роль": "Спавн пехотинцев по трассе"},
    {"Название": "Aviator (Пилот)", "Магазин (CR)": 1000, "В бою ($)": 1200, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Single", "Дальность": "Вся карта", "Установка": "Земля", "Совет": "Патрулирует всю карту и сбрасывает бомбы сверху.", "Роль": "Воздушная поддержка по всей карте"},
    {"Название": "Flamethrower (Огнемет)", "Магазин (CR)": 1000, "В бою ($)": 600, "Рейтинг": 6, "Тир": "C", "Тип атаки": "Splash", "Дальность": "Короткий", "Установка": "Земля", "Совет": "Поджигает толпы, но не бьёт огненных Lava (20 волна).", "Роль": "Поджог врагов по области"},
    {"Название": "Mercenary (Наемник)", "Магазин (CR)": 1000, "В бою ($)": 850, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Single", "Дальность": "Средний", "Установка": "Земля", "Совет": "Стабильный боец для удержания центра карты.", "Роль": "Штурмовик ранней и средней игры"},
    {"Название": "Marksman (Стрелок)", "Магазин (CR)": 1100, "В бою ($)": 725, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Single", "Дальность": "Далеко", "Установка": "Земля", "Совет": "Дальнобойная наземная альтернатива Снайперу.", "Роль": "Дальнобойный наземный стрелок"},
    {"Название": "Commando (Коммандо)", "Магазин (CR)": 1200, "В бою ($)": 1850, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Single", "Дальность": "Далеко", "Установка": "Земля", "Совет": "На 4–5 уровнях выпускает град ракет по боссам.", "Роль": "Плазменная пушка и ракеты"},
    {"Название": "Commander (Командир)", "Магазин (CR)": 1200, "В бою ($)": 700, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Support", "Дальность": "Средний", "Установка": "Земля", "Совет": "Прожимай Call to Arms на Boss3, Boss4, Guardian и Void!", "Роль": "Ускорение атаки башен (S+ мета)"},
    {"Название": "Anarchist (Анархист)", "Магазин (CR)": 1400, "В бою ($)": 650, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Support", "Дальность": "Средний", "Установка": "Земля", "Совет": "Эксклюзив режима Versus: поджигает дорогу коктейлями Молотова.", "Роль": "Versus-башня контроля толпы"},
    {"Название": "DJ (Диджей)", "Магазин (CR)": 1400, "В бою ($)": 950, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Support", "Дальность": "Средний", "Установка": "Земля", "Совет": "Даёт скидку 20% на все апгрейды рядом и расширяет радиус.", "Роль": "Скидка 20% + бафф дальности (S+ мета)"},
    {"Название": "Railgunner (Рейлганнер)", "Магазин (CR)": 2200, "В бою ($)": 2450, "Рейтинг": 9, "Тир": "S", "Тип атаки": "Single", "Дальность": "Очень далеко", "Установка": "Клифф", "Совет": "Ставь на клиффы под DJ и Commander для мощных выстрелов.", "Роль": "Рельсотрон с возвышенности (S мета)"},
    {"Название": "Plasma Trooper (Плазменный Солдат)", "Магазин (CR)": 2400, "В бою ($)": 1800, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Spread/Multiple", "Дальность": "Далеко", "Установка": "Земля", "Совет": "Стабильный высокий урон в поздней игре.", "Роль": "Тяжёлый футуристичный стрелок"},
    {"Название": "Phaser (Фейзер)", "Магазин (CR)": 2600, "В бою ($)": 3200, "Рейтинг": 9, "Тир": "S", "Тип атаки": "Single", "Дальность": "Далеко", "Установка": "Земля", "Совет": "Главный плавитель боссов: урон луча растёт каждую секунду.", "Роль": "Непрерывный лазер по боссам (S мета)"},
    {"Название": "Zed (Зед)", "Магазин (CR)": 5400, "В бою ($)": 5650, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Spawner", "Дальность": "Вся трасса", "Установка": "Земля", "Совет": "На L5 спавнит танк на 3,000 хп с рельсотроном (лимит 5 шт.).", "Роль": "Фабрика тяжёлых танков (S+ мета)"},
    {"Название": "Golden Scout (Золотой Скаут)", "Магазин (CR)": 3500, "В бою ($)": 690, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Single", "Дальность": "Далеко", "Установка": "Земля", "Совет": "Открывается после 150 побед — лучший юнит для старта со 2-й волны.", "Роль": "Трофей за 150 побед (S+ мета)"},
    {"Название": "Golden Commando (Золотой Коммандо)", "Магазин (CR)": 8500, "В бою ($)": 2800, "Рейтинг": 10, "Тир": "S+", "Тип атаки": "Single", "Дальность": "Далеко", "Установка": "Земля", "Совет": "Открывается после 250 побед — рекордсмен по урону в игре.", "Роль": "Трофей за 250 побед (S+ мета)"},
    {"Название": "Scarecrow / Elf / Hallowboomer", "Магазин (CR)": 0, "В бою ($)": 600, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Event", "Дальность": "Средний", "Установка": "Земля", "Совет": "Ивентовые награды Хэллоуина 2017/2018 и Рождества 2017.", "Роль": "Праздничные ивентовые башни"},
    {"Название": "Sleeter / Graveyard / Harpoon Hunter", "Магазин (CR)": 0, "В бою ($)": 700, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Event", "Дальность": "Далеко", "Установка": "Земля / Клифф", "Совет": "Награды ивентов Зима 2019, Хэллоуин 2020 и Зима 2022.", "Роль": "Редкие триумф-башни ивентов"},
    {"Название": "Red Scout / Red Sniper / Huntsman", "Магазин (CR)": 0, "В бою ($)": 500, "Рейтинг": 8, "Тир": "A", "Тип атаки": "Exclusive", "Дальность": "Далеко", "Установка": "Земля / Клифф", "Совет": "Эксклюзивы за победы в турнирах и вклад в игру.", "Роль": "Турнирные башни"},
    {"Название": "Archer / Stunner / Knifer", "Магазин (CR)": 0, "В бою ($)": 500, "Рейтинг": 7, "Тир": "B", "Тип атаки": "Exclusive", "Дальность": "Средний", "Установка": "Земля", "Совет": "Закрытые башни только для администрации и разработчиков.", "Роль": "Админ-эксклюзивы"},
    {"Название": "Tweeter / Patrioteer / Snowballer", "Магазин (CR)": 500, "В бою ($)": 400, "Рейтинг": 6, "Тир": "C", "Тип атаки": "Exclusive", "Дальность": "Средний", "Установка": "Земля", "Совет": "Выдавались по промокодам и временно за 500 CR.", "Роль": "Промокод- и лимитированные башни"},
    {"Название": "Resting Soldier / Monkey / poopi / Ice Cream", "Магазин (CR)": 100, "В бою ($)": 100, "Рейтинг": 2, "Тир": "Фан", "Тип атаки": "Event", "Дальность": "Вся трасса", "Установка": "Земля", "Совет": "Первоапрельские шуточные башни 2020–2026 годов.", "Роль": "Первоапрельские эксклюзивы"},
]
ZOMBIES = [
    {"Враг": "Normal", "Этап": "Early Game", "Волна": 1, "Здоровье": 4, "Скорость": "Обычная", "Особенности": "Базовый враг первой волны"},
    {"Враг": "Speedy", "Этап": "Early Game", "Волна": 3, "Здоровье": 4, "Скорость": "Быстрая", "Особенности": "Быстро пробегает мимо медленных юнитов"},
    {"Враг": "Slow", "Этап": "Early Game", "Волна": 5, "Здоровье": 16, "Скорость": "Медленная", "Особенности": "Повышенный запас прочности"},
    {"Враг": "Boss1", "Этап": "Early Game", "Волна": 8, "Здоровье": 100, "Скорость": "Медленная", "Особенности": "Первый мини-босс матча"},
    {"Враг": "Hidden", "Этап": "Early Game", "Волна": 10, "Здоровье": 15, "Скорость": "Быстрая", "Особенности": "Невидимка, нужны детекторы"},
    {"Враг": "Mystery", "Этап": "Early Game", "Волна": 11, "Здоровье": 25, "Скорость": "Обычная", "Особенности": "При гибели спавнит случайного врага"},
    {"Враг": "Necromancer", "Этап": "Early Game", "Волна": 14, "Здоровье": 150, "Скорость": "Медленная", "Особенности": "Призывает скелетов на трассу"},
    {"Враг": "Boss2", "Этап": "Mid Game", "Волна": 17, "Здоровье": 1600, "Скорость": "Медленная", "Особенности": "Тяжелый босс середины игры на 1600 хп"},
    {"Враг": "Lava", "Этап": "Mid Game", "Волна": 20, "Здоровье": 500, "Скорость": "Обычная", "Особенности": "Не получает урон от огня"},
    {"Враг": "Hidden Boss", "Этап": "Mid Game", "Волна": 23, "Здоровье": 800, "Скорость": "Быстрая", "Особенности": "Быстрый невидимый босс на 800 хп"},
    {"Враг": "Boss3", "Этап": "Late Game", "Волна": 25, "Здоровье": 3000, "Скорость": "Медленная", "Особенности": "Требует фокусированного урона"},
    {"Враг": "Lightning", "Этап": "Mid Game", "Волна": 27, "Здоровье": 450, "Скорость": "Очень быстрая", "Особенности": "Сверхбыстрый прорыв к базе"},
    {"Враг": "Necromancer Boss", "Этап": "Late Game", "Волна": 30, "Здоровье": 15000, "Скорость": "Медленная", "Особенности": "Спавнит сильных миньонов"},
    {"Враг": "Boss4", "Этап": "Late Game", "Волна": 32, "Здоровье": 20000, "Скорость": "Медленная", "Особенности": "Мощный предфинальный титан"},
    {"Враг": "Guardian", "Этап": "Late Game", "Волна": 40, "Здоровье": 60000, "Скорость": "Медленная", "Особенности": "Выходит перед финальным боссом и оглушает юнитов"},
    {"Враг": "Void", "Этап": "Late Game", "Волна": 40, "Здоровье": 500000, "Скорость": "Чрезвычайно медленная", "Особенности": "Финальный босс выживания на 500к хп"},
]

MAPS = [
    {"Карта": "Dead End Valley", "Длина (Wiki)": "Very Short", "Оценка длины": 2, "Особенности": "Очень короткая трасса"},
    {"Карта": "Grasslands", "Длина (Wiki)": "Very Short", "Оценка длины": 3, "Особенности": "Классическая карта с петлей"},
    {"Карта": "Mars", "Длина (Wiki)": "Very Short", "Оценка длины": 3, "Особенности": "Короткая открытая карта"},
    {"Карта": "Farm Fields / Castle / City", "Длина (Wiki)": "Short", "Оценка длины": 4, "Особенности": "Хорошие повороты под сплеш"},
    {"Карта": "Canyon / Pond / Arctic", "Длина (Wiki)": "Medium", "Оценка длины": 6, "Особенности": "Средняя длина с клиффами"},
    {"Карта": "Military Base / Cyber Quarters", "Длина (Wiki)": "Long", "Оценка длины": 8, "Особенности": "Длинная карта для лейта"},
    {"Карта": "Borderlands / Midnight Road", "Длина (Wiki)": "Very Long", "Оценка длины": 10, "Особенности": "Максимально длинная трасса"},
]
def switch_section(target_name):
    st.session_state.active_section = target_name

with st.sidebar:
    st.markdown("## ⚔️ TOWER BATTLES")
    st.caption("База знаний игры от Planet3arth")
    st.divider()

    chosen_theme = st.selectbox(
        "🎨 Цвет интерфейса:",
        list(THEMES.keys()),
        index=list(THEMES.keys()).index(st.session_state.ui_theme)
    )
    if chosen_theme != st.session_state.ui_theme:
        st.session_state.ui_theme = chosen_theme
        for k, v in THEMES[chosen_theme].items():
            st.config.set_option(f"theme.{k}", v)
        st.rerun()

    st.divider()
    nav_items = [
        "🏰 Каталог башен (Towers)",
        "🏆 Тир-лист и Мета (Meta)",
        "🛡️ Сборщик колоды (Loadout)",
        "🧟 Зомби и Боссы (Zombies)",
        "🗺️ Карты и Стратегии",
        "💸 Калькулятор скидки DJ",
        "👻 Секретная волна 0000000"
    ]
    section = st.radio("Разделы Wiki:", nav_items, key="active_section")
    st.divider()
    c_sb1, c_sb2 = st.columns(2)
    c_sb1.metric("Башни", len(TOWERS))
    c_sb2.metric("Враги", len(ZOMBIES))

main_col, right_col = st.columns((3.2, 1), gap="large")

with right_col:
    with st.container(border=True):
        st.markdown("### ⚡ Быстрые кнопки")
        st.button("🛡️ Собрать колоду", width="stretch", on_click=switch_section, args=("🛡️ Сборщик колоды (Loadout)",))
        st.button("🏆 Открыть Тир-лист", width="stretch", on_click=switch_section, args=("🏆 Тир-лист и Мета (Meta)",))
        st.button("💸 Калькулятор DJ", width="stretch", on_click=switch_section, args=("💸 Калькулятор скидки DJ",))
        st.button("👻 Волна 0000000", width="stretch", on_click=switch_section, args=("👻 Секретная волна 0000000",))

    with st.container(border=True):
        st.markdown("### 🎲 Случайная колода")
        if st.button("Крутить 5 башен", width="stretch"):
            st.session_state.random_deck = random.sample([t["Название"] for t in TOWERS], 5)
        if st.session_state.random_deck:
            for idx, item in enumerate(st.session_state.random_deck, 1):
                st.write(f"**{idx}.** {item}")

    with st.container(border=True):
        st.markdown("### 📌 Шпаргалка волн")
        st.markdown(
            "- **Волна 8:** `Boss1` (100 хп)\n"
            "- **Волна 10:** `Hidden` (анти-стелс)\n"
            "- **Волна 17:** `Boss2` (1,600 хп)\n"
            "- **Волна 20:** `Lava` (иммун к огню)\n"
            "- **Волна 23:** `Hidden Boss` (800 хп)\n"
            "- **Волна 25:** `Boss3` (3,000 хп)\n"
            "- **Волна 32:** `Boss4` (20,000 хп)\n"
            "- **Волна 40:** `2x Guardian` (60k) + `Void` (500k)"
        )

with main_col:
    st.title("⚔️ Tower Battles Wiki")
    st.caption("Интерактивная энциклопедия башен, тир-листов, боссов, карт и стратегий")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Башен в базе", f"{len(TOWERS)} поз.", "Включая 19 эксклюзивов")
    m2.metric("S+ Мета башни", "6 юнитов", "Farm, DJ, Commander, Zed...")
    m3.metric("Трофейные башни", "150 и 250 🏆", "Golden Scout & Commando")
    m4.metric("Финальный босс", "Void (40 волна)", "500,000 хп + Guardian 60k")

    st.divider()

    if section == "🏰 Каталог башен (Towers)":
        st.subheader("🔍 Инспектор башни")
        selected_tower_name = st.selectbox(
            "Выбери любую башню из списка:",
            [t["Название"] for t in TOWERS],
            index=None,
            placeholder="Нажми сюда и выбери башню..."
        )

        if selected_tower_name:
            t_info = next(t for t in TOWERS if t["Название"] == selected_tower_name)
            with st.container(border=True):
                top_c1, top_c2 = st.columns((3, 1))
                top_c1.markdown(f"### {t_info['Название']} — Тир `{t_info['Тир']}`")
                top_c1.write(f"**Описание:** {t_info['Роль']}")
                top_c2.markdown(f"**Тип (Wiki):** `{t_info['Тип атаки']}`\n\n**Рейтинг:** `{t_info['Рейтинг']}/10`")

                ic1, ic2, ic3, ic4 = st.columns(4)
                ic1.metric("Цена в магазине", f"{t_info['Магазин (CR)']} CR")
                ic2.metric("Установка в бою", f"${t_info['В бою ($)']}")
                ic3.metric("Категория Wiki", t_info["Тип атаки"])
                ic4.metric("Место и дальность", f"{t_info['Установка']} • {t_info['Дальность']}")

                st.markdown(f"💡 **Совет по тактике:** {t_info['Совет']}")

        st.subheader("📊 Сравнительная таблица всех башен")
        f1, f2, f3 = st.columns((2, 1, 1))
        query = f1.text_input("Поиск по названию или роли:", placeholder="Введи название башни...")
        cats = ["Все типы"] + sorted(list({t["Тип атаки"] for t in TOWERS}))
        chosen_cat = f2.selectbox("Тип атаки (Wiki):", cats)
        sort_by = f3.selectbox("Сортировка:", ["По рейтингу (лучшие сверху)", "Цена в магазине (по возрастанию)", "Цена в магазине (по убыванию)", "Цена в бою ($)"])

        filtered = [
            t for t in TOWERS
            if (query.lower() in t["Название"].lower() or query.lower() in t["Роль"].lower())
            and (chosen_cat == "Все типы" or t["Тип атаки"] == chosen_cat)
        ]

        if sort_by == "По рейтингу (лучшие сверху)":
            filtered.sort(key=lambda x: x["Рейтинг"], reverse=True)
        elif sort_by == "Цена в магазине (по возрастанию)":
            filtered.sort(key=lambda x: x["Магазин (CR)"])
        elif sort_by == "Цена в магазине (по убыванию)":
            filtered.sort(key=lambda x: x["Магазин (CR)"], reverse=True)
        else:
            filtered.sort(key=lambda x: x["В бою ($)"])

        table_rows = [
            {
                "Название": t["Название"],
                "Рейтинг": t["Рейтинг"],
                "Тир": t["Тир"],
                "Магазин (CR)": t["Магазин (CR)"],
                "В бою ($)": t["В бою ($)"],
                "Тип атаки": t["Тип атаки"],
                "Дальность": t["Дальность"],
                "Установка": t["Установка"],
                "Роль": t["Роль"]
            }
            for t in filtered
        ]

        st.dataframe(
            table_rows,
            width="stretch",
            height=600,
            hide_index=True,
            column_config={
                "Рейтинг": st.column_config.ProgressColumn("Рейтинг", format="%d / 10", min_value=0, max_value=10),
                "Магазин (CR)": st.column_config.ProgressColumn("Магазин (CR)", format="%d CR", min_value=0, max_value=8500),
                "В бою ($)": st.column_config.ProgressColumn("В бою ($)", format="$%d", min_value=0, max_value=5650),
                "Роль": st.column_config.TextColumn("Роль в бою", width="large"),
            }
        )
    elif section == "🏆 Тир-лист и Мета (Meta)":
        st.subheader("🏆 Тир-лист лучших юнитов Tower Battles (по мете Wiki)")
        st.write("Распределение башен по их реальной силе в режимах **Survival (40 волн)** и **Versus (1v1 / 2v2)**:")

        t_splus, t_s, t_a, t_b = st.tabs(["🔥 S+ Тир (Абсолютная мета)", "⚡ S Тир (Топ DPS)", "🛡️ A Тир (Сильные)", "📦 B / C Тир (Ситуативные)"])

        with t_splus:
            for tw in [x for x in TOWERS if x["Тир"] == "S+"]:
                with st.container(border=True):
                    st.markdown(f"### {tw['Название']} — `{tw['Магазин (CR)']} CR` | В бою: `${tw['В бою ($)']}`")
                    st.write(tw["Совет"])

        with t_s:
            for tw in [x for x in TOWERS if x["Тир"] == "S"]:
                with st.container(border=True):
                    st.markdown(f"### {tw['Название']} — `{tw['Магазин (CR)']} CR` | В бою: `${tw['В бою ($)']}`")
                    st.write(tw["Совет"])

        with t_a:
            for tw in [x for x in TOWERS if x["Тир"] == "A"]:
                with st.container(border=True):
                    st.markdown(f"### {tw['Название']} — `{tw['Магазин (CR)']} CR` | В бою: `${tw['В бою ($)']}`")
                    st.write(tw["Совет"])

        with t_b:
            for tw in [x for x in TOWERS if x["Тир"] in ("B", "C", "Фан")]:
                with st.container(border=True):
                    st.markdown(f"### {tw['Название']} (`Тир {tw['Тир']}`) — `{tw['Магазин (CR)']} CR` | В бою: `${tw['В бою ($)']}`")
                    st.write(tw["Совет"])

    elif section == "🛡️ Сборщик колоды (Loadout)":
        st.subheader("🛡️ Конструктор колоды (5 слотов)")
        st.write("Выбери до **5 башен** вручную, чтобы рассчитать общую стоимость колоды и проверить её баланс:")

        names = [t["Название"] for t in TOWERS]
        picked = st.multiselect(
            "Выбери башни в свою колоду (максимум 5):",
            options=names,
            default=list(),
            placeholder="Нажми сюда и выбери до 5 башен...",
            max_selections=5
        )

        total_shop_cost = sum(t["Магазин (CR)"] for t in TOWERS if t["Название"] in picked)
        total_place_cost = sum(t["В бою ($)"] for t in TOWERS if t["Название"] in picked)

        sc1, sc2, sc3 = st.columns(3)
        sc1.metric("Заполнено слотов", f"{len(picked)} / 5")
        sc2.metric("Стоимость в магазине", f"{total_shop_cost} CR")
        sc3.metric("Цена 1-й установки в бою", f"${total_place_cost}")

        cols = st.columns(5)
        for idx in range(5):
            with cols[idx]:
                with st.container(border=True):
                    if idx < len(picked):
                        tower_obj = next(t for t in TOWERS if t["Название"] == picked[idx])
                        st.markdown(f"**Слот {idx + 1}** (`Тир {tower_obj['Тир']}`)")
                        st.markdown(f"#### {tower_obj['Название']}")
                        st.caption(f"{tower_obj['Тип атаки']} • {tower_obj['Установка']}")
                        st.write(f"Магазин: **{tower_obj['Магазин (CR)']} CR**")
                        st.write(f"В бою: **${tower_obj['В бою ($)']}**")
                    else:
                        st.markdown(f"**Слот {idx + 1}**")
                        st.markdown("#### Пусто")
                        st.caption("Не выбрано")

        if picked:
            st.divider()
            st.subheader("📋 Анализ баланса колоды")
            has_farm = any("Farm" in x for x in picked)
            has_early = any(k in x for x in picked for k in ["Scout", "Soldier", "Shotgunner", "Enforcer", "Patrol", "Fragger", "Mortar", "Tuber", "Mercenary", "Cryo-Gunner"])
            has_support = any(k in x for x in picked for k in ["DJ", "Commander", "Cryo-Gunner"])
            has_late = any(k in x for x in picked for k in ["Zed", "Phaser", "Railgunner", "Commando", "Plasma Trooper"])

            notes = list()
            if not has_early:
                notes.append("⚠️ **Нет начального дефа** (например, **Golden Scout** за $690, **Enforcer** за $350 или **Mortar** за $800).")
            if not has_farm:
                notes.append("⚠️ **Нет Farm (Фермы)** — в поздней игре будет сложно накопить на дорогие апгрейды.")
            if not has_support:
                notes.append("💡 Можно добавить **DJ (1,400 CR)** для скидки на апгрейды или **Commander (1,200 CR)** для скорости стрельбы.")
            if not has_late:
                notes.append("⚠️ **Нет мощного лейт-юнита** (**Zed**, **Phaser**, **Railgunner**) для убийства **Void** на 40-й волне.")
            if not notes:
                notes.append("✅ **Идеально сбалансированная колода:** есть начальный деф, экономика, поддержка и урон по боссам!")

            for line in notes:
                st.markdown(line)

    elif section == "🧟 Зомби и Боссы (Zombies)":
        st.subheader("🧟 Враги и боссы по официальной Tower Battles Wiki")

        selected_boss = st.selectbox(
            "🔍 Инспектор врага / босса (нажми, чтобы открыть карточку):",
            [z["Враг"] for z in ZOMBIES],
            index=None,
            placeholder="Выбери врага или босса (например, Void или Guardian)..."
        )
        if selected_boss:
            z_info = next(z for z in ZOMBIES if z["Враг"] == selected_boss)
            with st.container(border=True):
                st.markdown(f"### {z_info['Враг']} (`{z_info['Этап']}`)")
                zc1, zc2, zc3 = st.columns(3)
                zc1.metric("Волна появления", f"Волна {z_info['Волна']}")
                zc2.metric("Запас здоровья", f"{z_info['Здоровье']} хп")
                zc3.metric("Скорость движения", z_info["Скорость"])
                st.write(f"**Особенности и тактика:** {z_info['Особенности']}")

        zf1, zf2 = st.columns((2, 1))
        z_search = zf1.text_input("Поиск врага:", placeholder="Например: Void, Guardian, Hidden, Lava...")
        stage_filter = zf2.selectbox("Этап игры (Wiki):", ["Все этапы", "Early Game", "Mid Game", "Late Game"])

        z_filtered = [
            z for z in ZOMBIES
            if (z_search.lower() in z["Враг"].lower() or z_search.lower() in z["Особенности"].lower())
            and (stage_filter == "Все этапы" or z["Этап"] == stage_filter)
        ]
        st.dataframe(
            z_filtered,
            width="stretch",
            height=600,
            hide_index=True,
            column_config={
                "Волна": st.column_config.ProgressColumn("Волна", format="Волна %d", min_value=1, max_value=40),
                "Здоровье": st.column_config.ProgressColumn("Здоровье (хп)", format="%d хп", min_value=1, max_value=500000),
                "Особенности": st.column_config.TextColumn("Особенности и тактика", width="large")
            }
        )

    elif section == "🗺️ Карты и Стратегии":
        st.subheader("🗺️ Карты Tower Battles (по длине трассы на Wiki)")
        diff_filter = st.selectbox("Фильтр по длине карты:", ["Все", "Very Short", "Short", "Medium", "Long", "Very Long"])
        m_filtered = [m for m in MAPS if diff_filter == "Все" or m["Длина (Wiki)"] == diff_filter]

        st.dataframe(
            m_filtered,
            width="stretch",
            hide_index=True,
            column_config={
                "Оценка длины": st.column_config.ProgressColumn("Длина трассы", format="%d / 10", min_value=1, max_value=10),
                "Особенности": st.column_config.TextColumn("Особенности карты", width="large")
            }
        )
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                st.markdown("### 🏆 Survival (40 волн)")
                st.markdown(
                    "- **1–8 волны:** ставь недорогой деф (**Golden Scout** за $690, **Enforcer** за $350 или **Mortar** за $800) к выходу **Boss1** на 8-й волне и ставь первые **Farm**.\n"
                    "- **10–23 волны:** к 10-й волне поставь детекторы **Hidden**, к 17-й готовься к **Boss2 (1,600 хп)**, к 20-й — к **Lava**, а к 23-й — к **Hidden Boss (800 хп)**.\n"
                    "- **35–40 волны:** выводи в максимум **Zed**, **Phaser**, ставь **DJ** и прожимай способность **Commander** против **2x Guardian (60,000 хп)** и **Void (500,000 хп)**."
                )
        with c2:
            with st.container(border=True):
                st.markdown("### ⚔️ Versus (1v1 и 2v2)")
                st.markdown(
                    "- **Эко-спам:** отправка зомби противнику навсегда увеличивает твой доход ($) каждую волну.\n"
                    "- **Давление:** на 10-й волне можно заспамить соперника **Hidden**, а в лейте отправлять **Android**, **Mega Android** и **Endbringer (240,000 хп)**."
                )

    elif section == "💸 Калькулятор скидки DJ":
        st.subheader("💸 Калькулятор экономии с баффом DJ (-20%)")
        st.write("Введи стоимость апгрейда башни в бою (`$`), чтобы рассчитать скидку от **DJ**:")

        upgrade_cost = st.number_input("Стоимость апгрейда башни в бою ($):", min_value=0, max_value=200000, value=0, step=500)
        units_count = st.slider("Сколько таких башен ты планируешь прокачать:", min_value=1, max_value=15, value=1)

        discount = int(upgrade_cost * 0.20)
        final_price = upgrade_cost - discount
        total_saved = discount * units_count

        d1, d2, d3 = st.columns(3)
        d1.metric("Цена со скидкой DJ (-20%)", f"${final_price}", f"-${discount} с каждой")
        d2.metric("Общая цена без DJ", f"${upgrade_cost * units_count}")
        d3.metric("Чистая экономия денег", f"${total_saved}")

    elif section == "👻 Секретная волна 0000000":
        st.subheader("👻 Секретная 41-я волна: Data Point: 0000000")
        with st.container(border=True):
            st.markdown(
                "**Шанс появления:** **0.1% (1 из 1000)** сразу после победы над **Void (500,000 хп)** на 40-й волне в режиме **Survival** "
                "(или 100%, если на сервере находится создатель игры `Planet3arth`).\n\n"
                "### Что происходит при запуске волны:\n"
                "1. Вместо экрана победы верхняя панель волн начинает мигать и окрашивается в зелёный цвет.\n"
                "2. Появляются сообщения о сбое времени: *«heyy... that's weird.. shouldn't the game be over..?? Time is not right here. We're going back....»*.\n"
                "3. Загорается надпись **`Data Point: 0000000`**, и начинает играть трек *«Bombs for Throwing at You»* из игры **Portal 2**.\n\n"
                "### Состав врагов на 41-й волне (Wiki):\n"
                "- **Глючные враги:** `Issue`, `Error`, `Virus`, `Mystery2`, уникальные быстрые враги `m` и `J`.\n"
                "- **Парад главных боссов:** `Patient Zero`, `Necromancer Boss`, `Expired Jack`, `Jack`, `Guardian (60,000 хп)` и финальный **`Void (500,000 хп)`**."
            )
