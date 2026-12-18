"""
data.py — «база знаний» EcoSort на двух языках (русский и English).
Здесь только данные: категории, предметы, советы, достижения, правила баллов.
Категории и предметы хранятся под ПОСТОЯННЫМИ id (например "plastic"),
а названия берутся на выбранном языке. Поэтому JSON работает на любом языке.
"""
import i18n


def L(ru, en):
    """Создаёт текст на двух языках."""
    return {"ru": ru, "en": en}


def text(entry):
    """Выбирает текст на текущем языке из словаря {"ru": ..., "en": ...}."""
    return entry.get(i18n.get_language()) or entry["ru"]


# ---------- id категорий (ровно 6) ----------
PLASTIC = "plastic"
PAPER = "paper"
GLASS = "glass"
METAL = "metal"
ORGANIC = "organic"
NON_RECYCLABLE = "non_recyclable"

# Порядок категорий во всех списках программы
CATEGORY_IDS = [PLASTIC, PAPER, GLASS, METAL, ORGANIC, NON_RECYCLABLE]

# ---------- Описание категорий ----------
# color      — цвет карточки категории
# recyclable — можно ли отправить на переработку (для органики — в компост)
# name, status, can, cannot, prepare, where — тексты на двух языках
CATEGORIES = {
    PLASTIC: {
        "color": "#FFE08A",
        "recyclable": True,
        "name": L("Пластик", "Plastic"),
        "status": L("Перерабатывается", "Recyclable"),
        "can": L("Бутылки, флаконы, канистры, контейнеры, стаканчики из-под йогурта "
                 "(маркировка 1 PET, 2 HDPE, 5 PP).",
                 "Bottles, flasks, jerrycans, containers, yogurt cups "
                 "(marking 1 PET, 2 HDPE, 5 PP)."),
        "cannot": L("Грязную жирную посуду, игрушки, предметы из смеси материалов.",
                    "Dirty greasy dishes, toys, items made of mixed materials."),
        "prepare": L("Опорожни, сполосни, сними крышку и сомни, чтобы занимало меньше места. "
                     "Этикетку снимать необязательно.",
                     "Empty, rinse, remove the cap and squash it so it takes less space. "
                     "Labels need not be removed."),
        "where": L("Контейнер для пластика, пункт приёма вторсырья, экоакции.",
                   "Plastic container, recyclables collection point, eco campaigns."),
    },
    PAPER: {
        "color": "#9EC9F5",
        "recyclable": True,
        "name": L("Бумага и картон", "Paper and cardboard"),
        "status": L("Перерабатывается", "Recyclable"),
        "can": L("Газеты, журналы, тетради, офисную бумагу, картонные коробки, гофрокартон.",
                 "Newspapers, magazines, notebooks, office paper, cardboard boxes, "
                 "corrugated cardboard."),
        "cannot": L("Жирную и мокрую бумагу, кассовые чеки, ламинированную и фольгированную "
                    "бумагу, салфетки.",
                    "Greasy and wet paper, till receipts, laminated and foil-coated paper, napkins."),
        "prepare": L("Держи бумагу сухой и чистой. Коробки разбери и сложи плоско, "
                     "большие куски скотча сними.",
                     "Keep paper dry and clean. Flatten boxes and remove big pieces of tape."),
        "where": L("Контейнер для бумаги, пункт приёма макулатуры, школьные акции сбора макулатуры.",
                   "Paper container, waste paper collection point, school paper drives."),
    },
    GLASS: {
        "color": "#9EE6B4",
        "recyclable": True,
        "name": L("Стекло", "Glass"),
        "status": L("Перерабатывается", "Recyclable"),
        "can": L("Стеклянные бутылки и банки из-под еды и напитков.",
                 "Glass bottles and jars from food and drinks."),
        "cannot": L("Зеркала, лампочки, оконное стекло, жаропрочную посуду, хрусталь, керамику, "
                    "фарфор.",
                    "Mirrors, light bulbs, window glass, heat-resistant cookware, crystal, "
                    "ceramics, porcelain."),
        "prepare": L("Опорожни и сполосни. Крышку сними и сдай отдельно (как металл или пластик). "
                     "Этикетку снимать необязательно.",
                     "Empty and rinse. Take off the cap and hand it in separately (as metal or "
                     "plastic). Labels need not be removed."),
        "where": L("Контейнер для стекла, пункт приёма стеклотары.",
                   "Glass container, glass collection point."),
    },
    METAL: {
        "color": "#C9CED6",
        "recyclable": True,
        "name": L("Металл", "Metal"),
        "status": L("Перерабатывается", "Recyclable"),
        "can": L("Алюминиевые и консервные банки, чистую фольгу, металлические крышки, проволоку.",
                 "Aluminium and tin cans, clean foil, metal lids, wire."),
        "cannot": L("Батарейки, баллончики с остатками, многослойные упаковки (например, от "
                    "чипсов), грязную фольгу.",
                    "Batteries, cans with leftovers, multi-layer packaging (for example chip bags), "
                    "dirty foil."),
        "prepare": L("Опорожни и сполосни. Консервную банку можно сплющить, "
                     "острую крышку загни внутрь.",
                     "Empty and rinse. A tin can may be crushed; bend a sharp lid inside."),
        "where": L("Контейнер для металла, пункт приёма металлолома.",
                   "Metal container, scrap metal collection point."),
    },
    ORGANIC: {
        "color": "#D9B99B",
        "recyclable": True,
        "name": L("Органические отходы", "Organic waste"),
        "status": L("Перерабатывается в компост", "Recyclable into compost"),
        "can": L("Кожуру овощей и фруктов, чайную заварку, кофейную гущу, яичную скорлупу, листья.",
                 "Fruit and vegetable peels, tea leaves, coffee grounds, eggshells, leaves."),
        "cannot": L("Мясо, рыбу, кости, молочное и жирную готовую еду (в домашний компост их не "
                    "кладут).",
                    "Meat, fish, bones, dairy and greasy cooked food (they do not go in home "
                    "compost)."),
        "prepare": L("Собирай отдельно в ведро с крышкой. Освободи от упаковки и пакетиков.",
                     "Collect separately in a bin with a lid. Remove packaging and bags."),
        "where": L("Домашний или дачный компост, компостер, специальные контейнеры для органики.",
                   "Home or garden compost, composter, special organic waste containers."),
    },
    NON_RECYCLABLE: {
        "color": "#F1A1A1",
        "recyclable": False,
        "name": L("Неперерабатываемые отходы", "Non-recyclable waste"),
        "status": L("Не перерабатывается", "Not recyclable"),
        "can": L("Использованные салфетки, подгузники, окурки, чеки, керамику, зеркала, "
                 "грязную многослойную упаковку.",
                 "Used napkins, diapers, cigarette butts, receipts, ceramics, mirrors, "
                 "dirty multi-layer packaging."),
        "cannot": L("Всё, что можно сдать на переработку: сначала проверь другие категории!",
                    "Everything that can be recycled: check the other categories first!"),
        "prepare": L("Упакуй в пакет, чтобы не пачкать контейнер. "
                     "Опасные отходы (батарейки, лампочки) НЕ выбрасывай в общий бак.",
                     "Pack it in a bag so it does not dirty the bin. "
                     "Hazardous waste (batteries, lamps) does NOT go in the general bin."),
        "where": L("Общий контейнер для смешанных отходов; опасные отходы — в специальные пункты "
                   "приёма.",
                   "General mixed waste container; hazardous waste goes to special collection "
                   "points."),
    },
}


def category_name(category):
    """Название категории на текущем языке."""
    return text(CATEGORIES[category]["name"])


def category_text(category, field):
    """Любое текстовое поле категории (status, can, cannot, prepare, where)."""
    return text(CATEGORIES[category][field])


# ---------- База отходов ----------
# Формат: (id, категория,
#          рус. название, рус. как подготовить, рус. частая ошибка,
#          англ. название, англ. как подготовить, англ. частая ошибка)
_ITEMS_RAW = [
    # --- Пластик / Plastic ---
    ("plastic_bottle", PLASTIC,
     "пластиковая бутылка", "Допей, сполосни, сомни и закрути крышку.",
     "Остатки напитка портят партию вторсырья.",
     "plastic bottle", "Finish the drink, rinse, squash it and screw the cap back on.",
     "Leftover drink spoils a whole batch of recyclables."),
    ("shampoo_bottle", PLASTIC,
     "флакон от шампуня", "Вылей остатки, сполосни водой, сомни.",
     "Дозатор из разных материалов лучше снять, если он снимается.",
     "shampoo bottle", "Pour out what is left, rinse with water, squash it.",
     "A pump made of mixed materials is better removed if it comes off easily."),
    ("jerrycan", PLASTIC,
     "канистра", "Пустую канистру из-под воды опорожни, сполосни, сними пробку.",
     "Канистры из-под масла и химии в обычный контейнер не кладут.",
     "plastic jerrycan", "Empty a water jerrycan, rinse it and take off the cap.",
     "Jerrycans that held oil or chemicals do not go in the ordinary container."),
    ("food_container", PLASTIC,
     "контейнер для еды", "Выбрось остатки еды, помой тёплой водой, дай высохнуть.",
     "Грязный жирный контейнер не примут.",
     "food container", "Throw away the leftovers, wash with warm water, let it dry.",
     "A greasy dirty container will not be accepted."),
    ("yogurt_cup", PLASTIC,
     "стаканчик из-под йогурта", "Вымой от остатков, фольгированную крышку отдели.",
     "Крышка из фольги — отдельный отход, её выбрасывают в общий мусор.",
     "yogurt cup", "Wash out the leftovers and peel off the foil lid.",
     "The foil lid is a separate waste: it goes in general waste."),
    ("bottle_cap", PLASTIC,
     "крышка от бутылки", "Закрути на бутылку или собери и сдай отдельно.",
     "Крышки иногда делают из другого пластика, поэтому их собирают отдельно.",
     "bottle cap", "Screw it onto the bottle, or collect caps and hand them in separately.",
     "Caps are sometimes made of a different plastic, so they are collected separately."),
    ("plastic_bag", PLASTIC,
     "пакет-майка", "Сложи чистые пакеты вместе и сдай в пункт приёма плёнки.",
     "В обычный контейнер пакеты часто не берут: они наматываются на сортировочную линию. "
     "Лучше брать меньше пакетов.",
     "plastic bag", "Fold clean bags together and take them to a plastic film collection point.",
     "Bags are often not accepted in the ordinary container: they wrap around sorting "
     "machines. Better to take fewer bags."),
    ("plastic_film", PLASTIC,
     "пластиковая плёнка", "Сними с коробок, собери чистую плёнку и сдай в пункт приёма.",
     "Грязную и мокрую плёнку не принимают.",
     "plastic film", "Remove it from boxes, gather clean film and hand it in at a collection point.",
     "Dirty and wet film is not accepted."),
    ("plastic_cup", PLASTIC,
     "пластиковый стакан", "Сполосни и сдай, если на дне есть маркировка 1, 2 или 5.",
     "Стаканы без маркировки могут не принять.",
     "plastic cup", "Rinse and hand in if the bottom has marking 1, 2 or 5.",
     "Cups without marking may not be accepted."),
    ("salad_pack", PLASTIC,
     "упаковка от салата", "Выбрось остатки еды и сполосни.",
     "Чёрный пластик сортировочные линии часто не распознают.",
     "salad packaging", "Throw away the food leftovers and rinse.",
     "Sorting lines often cannot detect black plastic."),

    # --- Бумага и картон / Paper ---
    ("newspaper", PAPER,
     "газета", "Сложи стопкой и держи сухой.",
     "Мокрые и испачканные газеты перерабатывать нельзя.",
     "newspaper", "Stack them and keep dry.",
     "Wet and dirty newspapers cannot be recycled."),
    ("magazine", PAPER,
     "журнал", "Сдай целиком, скрепки убирать необязательно.",
     "Журнал с мокрыми страницами не подойдёт.",
     "magazine", "Hand in whole, no need to remove staples.",
     "A magazine with wet pages will not do."),
    ("office_paper", PAPER,
     "офисная бумага", "Собери в стопку, бумага из принтера подходит.",
     "Бумагу с липкими стикерами лучше очистить.",
     "office paper", "Collect in a stack; printer paper is fine.",
     "Paper with sticky notes is better cleaned first."),
    ("cardboard_box", PAPER,
     "картонная коробка", "Разбери и сложи плоско, убери большие куски скотча.",
     "Внутри не должно остаться пенопласта и плёнки.",
     "cardboard box", "Flatten it and remove big pieces of tape.",
     "Make sure no polystyrene foam or film is left inside."),
    ("corrugated", PAPER,
     "гофрокартон", "Сложи плоско и свяжи стопкой.",
     "Намокший гофрокартон теряет качество.",
     "corrugated cardboard", "Flatten and tie in a stack.",
     "Wet corrugated cardboard loses quality."),
    ("notebook", PAPER,
     "тетрадь", "Сними пластиковую обложку и металлическую пружину, если есть.",
     "Пружина и пластик — не бумага, их нужно отделить.",
     "notebook", "Remove plastic covers and the metal spiral, if any.",
     "The spiral and plastic are not paper, they must be separated."),
    ("book", PAPER,
     "книга", "Если книга целая, отдай или обменяй. Старую сдай как макулатуру.",
     "Лучше отдать книгу, чем выбросить.",
     "book", "If the book is in good condition, give it away or swap it. "
             "Hand in an old one as waste paper.",
     "It is better to give a book away than to throw it out."),
    ("paper_bag", PAPER,
     "бумажный пакет", "Сложи плоско, верёвочные ручки удали.",
     "Пакет с пластиковым покрытием не принимают.",
     "paper bag", "Flatten it and remove string handles.",
     "A bag with a plastic coating is not accepted."),
    ("egg_carton", PAPER,
     "упаковка от яиц картонная", "Сдай в макулатуру или используй повторно.",
     "Пластиковую упаковку от яиц сдают как пластик.",
     "cardboard egg carton", "Hand it in with waste paper or reuse it.",
     "Plastic egg packaging is handed in as plastic."),
    ("paper_envelope", PAPER,
     "бумажный конверт", "Сдай в макулатуру.",
     "Конверты с плёнкой в «окошке» принимают в небольшом количестве.",
     "paper envelope", "Hand in with waste paper.",
     "Envelopes with a plastic window are accepted only in small amounts."),

    # --- Стекло / Glass ---
    ("glass_bottle", GLASS,
     "стеклянная бутылка", "Опорожни, сполосни, крышку сними.",
     "Разбитое стекло заверни в бумагу, чтобы не пораниться.",
     "glass bottle", "Empty, rinse, remove the cap.",
     "Wrap broken glass in paper so you do not get hurt."),
    ("glass_jar", GLASS,
     "стеклянная банка", "Опорожни и сполосни, крышку сдай отдельно.",
     "Банку можно использовать повторно для хранения.",
     "glass jar", "Empty and rinse; hand in the lid separately.",
     "A jar can be reused for storage."),
    ("jam_jar", GLASS,
     "банка из-под варенья", "Вымой, крышку сними.",
     "Железную крышку сдавай как металл.",
     "jam jar", "Wash it and take off the lid.",
     "Hand in the metal lid as metal."),
    ("wine_bottle", GLASS,
     "бутылка из-под вина", "Опорожни и сполосни, пробку сними.",
     "Пробка не относится к стеклу.",
     "wine bottle", "Empty and rinse, take out the cork.",
     "The cork is not glass."),
    ("baby_food_jar", GLASS,
     "баночка из-под детского питания", "Вымой, крышку сними.",
     "Этикетку снимать необязательно.",
     "baby food jar", "Wash and take off the lid.",
     "No need to remove the label."),
    ("oil_bottle", GLASS,
     "бутылка из-под масла", "Дай маслу стечь, протри бумажной салфеткой, сдай.",
     "Остатки масла загрязняют стекло.",
     "oil bottle", "Let the oil drain, wipe with a paper towel, hand in.",
     "Oil leftovers contaminate the glass."),
    ("coffee_jar", GLASS,
     "банка из-под кофе", "Вымой, крышку сними.",
     "Крышка отдельно: она из пластика или металла.",
     "coffee jar", "Wash and take off the lid.",
     "The lid goes separately: it is plastic or metal."),
    ("medicine_vial", GLASS,
     "стеклянный флакон от лекарства", "Опорожни и сполосни, пипетку и крышку сними.",
     "Просроченные лекарства в стекло не высыпай — это опасные отходы.",
     "glass medicine vial", "Empty and rinse; remove the dropper and cap.",
     "Do not pour expired medicines out into glass: they are hazardous waste."),
    ("perfume_bottle", GLASS,
     "флакон от духов", "Допользуй или вылей остатки, сними распылитель, если получается.",
     "Распылитель из смеси металла и пластика — отдельный отход.",
     "perfume bottle", "Use it up or pour out the rest, remove the sprayer if you can.",
     "A sprayer made of metal and plastic is a separate waste."),
    ("sauce_bottle", GLASS,
     "бутылка из-под соуса", "Опорожни и сполосни.",
     "Не сдавай бутылку с остатками соуса.",
     "sauce bottle", "Empty and rinse.",
     "Do not hand in a bottle with sauce still inside."),

    # --- Металл / Metal ---
    ("alu_can", METAL,
     "алюминиевая банка", "Допей, сполосни и сплющи.",
     "Не выбрасывай полную банку.",
     "aluminium can", "Finish the drink, rinse and crush.",
     "Do not throw away a full can."),
    ("tin_can", METAL,
     "консервная банка", "Опорожни, сполосни, острую крышку загни внутрь.",
     "Острые края опасны: будь осторожен.",
     "tin can", "Empty, rinse, bend the sharp lid inside.",
     "Sharp edges are dangerous: be careful."),
    ("foil", METAL,
     "фольга", "Чистую фольгу скомкай в шарик (больше кулака) и сдай.",
     "Грязную фольгу и фольгированные пакеты не принимают.",
     "foil", "Crumple clean foil into a ball (bigger than a fist) and hand it in.",
     "Dirty foil and foil bags are not accepted."),
    ("metal_lid", METAL,
     "металлическая крышка", "Сдай вместе с банкой или отдельно.",
     "Крышку с пластиковой вставкой лучше сдавать отдельно.",
     "metal lid", "Hand in with the jar or separately.",
     "A lid with a plastic insert is better handed in separately."),
    ("wire", METAL,
     "проволока", "Скрути и сдай в металлолом.",
     "Не оставляй острые концы торчать.",
     "wire", "Twist it up and take to scrap metal.",
     "Do not leave sharp ends sticking out."),
    ("key", METAL,
     "ключ", "Старые ключи сдай в металлолом.",
     "Не выбрасывай металл в общий мусор.",
     "key", "Take old keys to scrap metal.",
     "Do not throw metal into general waste."),
    ("aerosol_can", METAL,
     "пустой аэрозольный баллончик",
     "Полностью опорожни, не вскрывай и не грей, сдай в пункт приёма.",
     "Баллончик с остатками газа может взорваться.",
     "empty aerosol can",
     "Empty it completely, do not pierce or heat it, hand it in at a collection point.",
     "A can with gas left inside can explode."),
    ("old_pot", METAL,
     "старая кастрюля", "Если годится — отдай, если нет — сдай в металлолом.",
     "Ручки из пластика лучше снять.",
     "old pot", "If it is still good, give it away; if not, take it to scrap metal.",
     "Plastic handles are better removed."),
    ("nails_bolts", METAL,
     "гвозди и болты", "Собери в банку и сдай в металлолом.",
     "Мелкие предметы не россыпью, а в ёмкости.",
     "nails and bolts", "Collect in a jar and take to scrap metal.",
     "Keep small items in a container, not loose."),
    ("bottle_crown", METAL,
     "металлическая пробка от бутылки", "Собери и сдай вместе с металлом.",
     "Мелочь надо собирать, иначе она потеряется.",
     "metal bottle crown cap", "Collect and hand in with metal.",
     "Small items must be collected or they get lost."),

    # --- Органические отходы / Organic ---
    ("banana_peel", ORGANIC,
     "кожура банана", "Положи в компост или контейнер для органики.",
     "Не выбрасывай вместе с пластиком.",
     "banana peel", "Put in compost or an organic waste bin.",
     "Do not throw it out with plastic."),
    ("apple_core", ORGANIC,
     "огрызок яблока", "Положи в компост.",
     "Наклейки с фруктов нужно убрать.",
     "apple core", "Put in compost.",
     "Remove the stickers from fruit."),
    ("eggshell", ORGANIC,
     "яичная скорлупа", "Измельчи и положи в компост.",
     "Скорлупа полезна для компоста.",
     "eggshell", "Crush and put in compost.",
     "Shells are good for compost."),
    ("coffee_grounds", ORGANIC,
     "кофейная гуща", "Положи в компост или используй как удобрение.",
     "Бумажный фильтр можно класть вместе с гущей.",
     "coffee grounds", "Put in compost or use as fertiliser.",
     "A paper filter can go in with the grounds."),
    ("veg_scraps", ORGANIC,
     "остатки овощей", "Измельчи и положи в компост.",
     "Варёную жирную еду в компост не клади.",
     "vegetable scraps", "Chop up and put in compost.",
     "Do not put cooked greasy food in compost."),
    ("leaves", ORGANIC,
     "листья деревьев", "Собери и положи в компост.",
     "Больные листья лучше не компостировать.",
     "tree leaves", "Collect and put in compost.",
     "Diseased leaves are better not composted."),
    ("onion_peel", ORGANIC,
     "шелуха лука", "Положи в компост.",
     "Не смешивай с пластиком.",
     "onion peel", "Put in compost.",
     "Do not mix with plastic."),
    ("tea_leaves", ORGANIC,
     "чайная заварка", "Высыпь заварку в компост, пакетик отдельно.",
     "Многие чайные пакетики содержат пластик, их в компост не клади.",
     "used tea leaves", "Pour tea leaves into compost; the bag goes separately.",
     "Many tea bags contain plastic, do not put them in compost."),
    ("stale_bread", ORGANIC,
     "чёрствый хлеб",
     "Сделай сухари или крошки; испорченный хлеб в небольшом количестве положи в компост.",
     "Хлеб в большом количестве привлекает вредителей.",
     "stale bread",
     "Make croutons or breadcrumbs; a small amount of spoiled bread can go in compost.",
     "A lot of bread attracts pests."),
    ("wilted_flowers", ORGANIC,
     "увядшие цветы", "Положи в компост.",
     "Ленты и проволоку удали.",
     "wilted flowers", "Put in compost.",
     "Remove ribbons and wire."),

    # --- Неперерабатываемые отходы / Non-recyclable ---
    ("receipt", NON_RECYCLABLE,
     "кассовый чек", "Выбрось в общий мусор: термобумага покрыта химическим слоем.",
     "Чек — это не бумага для макулатуры.",
     "till receipt", "Put in general waste: thermal paper has a chemical coating.",
     "A receipt is not paper for recycling."),
    ("pizza_box", NON_RECYCLABLE,
     "жирная коробка от пиццы",
     "Чистую верхнюю крышку сдай в макулатуру, жирное дно выбрось в общий мусор, "
     "объедки — в органику.",
     "Жир портит бумажную массу.",
     "greasy pizza box",
     "Hand the clean top lid in with waste paper, put the greasy bottom in general waste, "
     "leftovers in organic waste.",
     "Grease ruins the paper pulp."),
    ("mirror", NON_RECYCLABLE,
     "зеркало", "Заверни, чтобы не пораниться, и выбрось в общий мусор.",
     "Зеркальное покрытие мешает переработке стекла.",
     "mirror", "Wrap it so nobody gets hurt and put it in general waste.",
     "The mirror coating gets in the way of glass recycling."),
    ("battery", NON_RECYCLABLE,
     "батарейка", "НЕ в общий бак! Сдай в специальный бокс (магазины, школы).",
     "Батарейки содержат вредные металлы.",
     "battery", "NOT in the general bin! Hand in at a special box (shops, schools).",
     "Batteries contain harmful metals."),
    ("light_bulb", NON_RECYCLABLE,
     "лампочка",
     "Энергосберегающие и люминесцентные лампы содержат ртуть: сдай в пункт приёма опасных "
     "отходов. Обычную лампу накаливания заверни и выбрось в общий мусор.",
     "Люминесцентную лампу нельзя разбивать.",
     "light bulb",
     "Energy-saving and fluorescent lamps contain mercury: take to a hazardous waste point. "
     "Wrap an ordinary incandescent bulb and put it in general waste.",
     "Never break a fluorescent lamp."),
    ("paper_cup", NON_RECYCLABLE,
     "одноразовый бумажный стакан", "Внутри пластиковая плёнка — выбрось в общий мусор.",
     "В большинстве мест такие стаканы не принимают как макулатуру.",
     "disposable paper cup", "It has a plastic film inside — put in general waste.",
     "In most places such cups are not accepted as waste paper."),
    ("used_napkin", NON_RECYCLABLE,
     "использованная салфетка", "Выбрось в общий мусор.",
     "Грязные салфетки в макулатуру не кладут.",
     "used napkin", "Put in general waste.",
     "Dirty napkins do not go with waste paper."),
    ("diaper", NON_RECYCLABLE,
     "подгузник", "Заверни в пакет и выбрось в общий мусор.",
     "Подгузник не перерабатывается.",
     "diaper", "Wrap in a bag and put in general waste.",
     "A diaper cannot be recycled."),
    ("ceramic_cup", NON_RECYCLABLE,
     "керамическая чашка", "Целую отдай, разбитую выбрось в общий мусор.",
     "Керамика и фарфор не идут в стеклотару.",
     "ceramic cup", "Give it away if whole; put a broken one in general waste.",
     "Ceramics and porcelain do not go in glass recycling."),
    ("cigarette_butt", NON_RECYCLABLE,
     "окурок", "Потуши и выбрось в общий мусор.",
     "Не бросай окурки на землю.",
     "cigarette butt", "Put it out and throw in general waste.",
     "Never throw butts on the ground."),
    ("chips_bag", NON_RECYCLABLE,
     "пакет из-под чипсов", "Многослойная упаковка, выбрось в общий мусор.",
     "Пластик и фольга склеены, разделить их нельзя.",
     "chips bag", "Multi-layer packaging, put in general waste.",
     "Plastic and foil are glued together and cannot be separated."),
    ("wet_wipes", NON_RECYCLABLE,
     "влажные салфетки", "Выбрось в общий мусор, но не в унитаз.",
     "Содержат пластиковые волокна.",
     "wet wipes", "Put in general waste, but never flush them.",
     "They contain plastic fibres."),
    ("chewing_gum", NON_RECYCLABLE,
     "жвачка", "Заверни в бумажку и выбрось в общий мусор.",
     "Жвачка загрязняет любые категории.",
     "chewing gum", "Wrap in paper and put in general waste.",
     "Gum contaminates every other category."),
    ("dish_sponge", NON_RECYCLABLE,
     "губка для посуды", "Выбрось в общий мусор.",
     "Это смесь материалов.",
     "dish sponge", "Put in general waste.",
     "It is a mix of materials."),
]

# Словарь: id предмета -> {"category": ..., "ru": {...}, "en": {...}}
BUILTIN_ITEMS = {}
for (_id, _category, _ru_name, _ru_how, _ru_mistake,
     _en_name, _en_how, _en_mistake) in _ITEMS_RAW:
    BUILTIN_ITEMS[_id] = {
        "category": _category,
        "ru": {"name": _ru_name, "how": _ru_how, "mistake": _ru_mistake},
        "en": {"name": _en_name, "how": _en_how, "mistake": _en_mistake},
    }


def localized_item(item_id):
    """Возвращает предмет с названием и текстами на текущем языке."""
    info = BUILTIN_ITEMS[item_id]
    entry = info[i18n.get_language()]
    return {"category": info["category"], "name": entry["name"],
            "how": entry["how"], "mistake": entry["mistake"]}


# Предметы для раздела «Частые ошибки» (id)
TRICKY_ITEMS = [
    "receipt", "pizza_box", "mirror", "battery",
    "foil", "plastic_bag", "paper_cup", "light_bulb",
]

# ---------- Правила баллов ----------
POINTS = {
    "gram_step": 50,      # 1 «единица» отходов = 50 грамм (минимум 1 единица)
    "sort": 1,            # баллов за единицу отсортированных отходов
    "recycle_bonus": 2,   # дополнительно за единицу, отправленную на переработку
    "first_of_day": 5,    # бонус за первую запись дня
    "quiz_correct": 3,    # баллов за верный ответ в тренажёре
}

MAX_GRAMS = 20000  # максимум граммов в одной записи

# ---------- Уровни: (минимум баллов, ключ названия в i18n.py) ----------
LEVELS = [
    (0, "level_novice"),
    (50, "level_helper"),
    (150, "level_hero"),
    (300, "level_guardian"),
]

# ---------- Экологический эффект (ориентировочные учебные оценки!) ----------
# Сколько кг CO2 примерно экономится, если переработать 1 кг отходов.
# Это упрощённые числа для учебного проекта, а не точные данные.
CO2_SAVED_PER_KG = {
    PLASTIC: 1.5,
    PAPER: 0.9,
    GLASS: 0.3,
    METAL: 4.0,
    ORGANIC: 0.2,
    NON_RECYCLABLE: 0.0,
}

# ---------- Достижения (условия проверяются в logic.py) ----------
ACHIEVEMENTS = [
    {"id": "first_step",
     "title": L("Первый шаг", "First step"),
     "description": L("Сделай первую запись в журнале сортировки.",
                      "Make your first entry in the sorting log.")},
    {"id": "glass_master",
     "title": L("Стеклянный мастер", "Glass master"),
     "description": L("Отсортируй 1000 г стекла.", "Sort 1000 g of glass.")},
    {"id": "plastic_expert",
     "title": L("Эксперт по пластику", "Plastic expert"),
     "description": L("Дай 10 верных ответов про пластик в тренажёре.",
                      "Give 10 correct answers about plastic in the trainer.")},
    {"id": "no_waste_day",
     "title": L("Ни грамма мимо", "Not a gram wasted"),
     "description": L("За один день отсортируй от 100 г, и всё отправь на переработку.",
                      "In one day sort at least 100 g and send all of it for recycling.")},
    {"id": "week_care",
     "title": L("Неделя заботы", "Week of care"),
     "description": L("Делай записи 7 дней подряд.", "Make entries 7 days in a row.")},
    {"id": "recycler",
     "title": L("Переработчик", "Recycler"),
     "description": L("Отправь на переработку 5000 г отходов.",
                      "Send 5000 g of waste for recycling.")},
    {"id": "quiz_pro",
     "title": L("Юный сортировщик", "Young sorter"),
     "description": L("Дай 10 верных ответов в тренажёре.",
                      "Give 10 correct answers in the trainer.")},
    {"id": "sharp_eye",
     "title": L("Меткий глаз", "Sharp eye"),
     "description": L("Ответь верно 5 раз подряд в тренажёре.",
                      "Answer correctly 5 times in a row in the trainer.")},
    {"id": "reducer",
     "title": L("Сократитель", "Reducer"),
     "description": L("За неделю отсортируй 1000 г и не превысь свою цель по неперерабатываемым "
                      "отходам.",
                      "In one week sort 1000 g and stay within your non-recyclable waste goal.")},
    {"id": "composter",
     "title": L("Компостёр", "Composter"),
     "description": L("Отсортируй 2000 г органических отходов.",
                      "Sort 2000 g of organic waste.")},
    {"id": "all_categories",
     "title": L("Знаток категорий", "Category expert"),
     "description": L("Сделай хотя бы одну запись в каждой из 6 категорий.",
                      "Make at least one entry in each of the 6 categories.")},
]

# ---------- Экосоветы: (id темы, текст на двух языках) ----------
# Названия тем лежат в i18n.py под ключами theme_<id>
THEME_IDS = ["reduce", "reuse", "sort", "recycle"]

TIPS = [
    # Сократи / Reduce
    ("reduce", L("Носи с собой многоразовую сумку, чтобы не брать пакеты в магазине.",
                 "Carry a reusable bag so you do not need plastic bags in shops.")),
    ("reduce", L("Пей из многоразовой бутылки или кружки вместо одноразовых.",
                 "Drink from a reusable bottle or mug instead of disposable ones.")),
    ("reduce", L("Выбирай товары без лишней упаковки или на развес.",
                 "Choose goods with little packaging or sold by weight.")),
    ("reduce", L("Планируй покупки продуктов, чтобы не выбрасывать испорченную еду.",
                 "Plan your food shopping so you do not throw away spoiled food.")),
    ("reduce", L("Используй обычную посуду вместо одноразовой.",
                 "Use ordinary dishes instead of disposable ones.")),
    ("reduce", L("Печатай только нужное и используй двустороннюю печать.",
                 "Print only what you need and use double-sided printing.")),
    ("reduce", L("Выбирай товары в больших упаковках, а не в маленьких порциях.",
                 "Buy larger packs instead of small single portions.")),
    ("reduce", L("Не бери рекламные буклеты и бесплатные пакеты, если они не нужны.",
                 "Do not take flyers and free bags if you do not need them.")),
    # Используй повторно / Reuse
    ("reuse", L("Стеклянные банки подойдут для хранения круп и мелочей.",
                "Glass jars are good for storing cereals and small things.")),
    ("reuse", L("Старая футболка может стать тряпкой для уборки.",
                "An old T-shirt can become a cleaning rag.")),
    ("reuse", L("Бумагу, напечатанную с одной стороны, используй как черновик.",
                "Use paper printed on one side as scrap paper.")),
    ("reuse", L("Из пластиковых бутылок получаются горшки для рассады.",
                "Plastic bottles can become pots for seedlings.")),
    ("reuse", L("Отдай или обменяй вещи, которые тебе не нужны, но ещё хорошие.",
                "Give away or swap things you no longer need but that are still good.")),
    # Сортируй / Sort
    ("sort", L("Разделяй отходы дома хотя бы на 2–3 контейнера: вторсырьё, органика, остальное.",
               "Split your waste at home into at least 2–3 bins: recyclables, organic, the rest.")),
    ("sort", L("Сполосни упаковку: чистое вторсырьё принимают охотнее.",
               "Rinse packaging: clean recyclables are accepted more willingly.")),
    ("sort", L("Ищи на упаковке значки переработки и цифры маркировки.",
               "Look for recycling symbols and numbers on packaging.")),
    ("sort", L("Не клади чистое вторсырьё вместе с грязным.",
               "Do not put clean recyclables together with dirty ones.")),
    ("sort", L("Опасные отходы (батарейки, лампочки) храни отдельно.",
               "Keep hazardous waste (batteries, lamps) separate.")),
    ("sort", L("Сомни бутылки и разбери коробки, чтобы они занимали меньше места.",
               "Squash bottles and flatten boxes so they take up less space.")),
    # Сдай / Recycle
    ("recycle", L("Узнай адрес ближайшего пункта приёма вторсырья.",
                  "Find the address of the nearest recyclables collection point.")),
    ("recycle", L("Копи вторсырьё и сдавай раз в неделю.",
                  "Collect recyclables and hand them in once a week.")),
    ("recycle", L("Сдавай батарейки в специальные боксы.",
                  "Hand in batteries at special boxes.")),
    ("recycle", L("Организуй сбор макулатуры в классе или школе.",
                  "Organise a waste paper drive in your class or school.")),
    ("recycle", L("Старую одежду и технику сдавай в специальные пункты, а не в мусорный бак.",
                  "Take old clothes and electronics to special points instead of the rubbish bin.")),
]