import sqlite3


def fill_db():
    conn = sqlite3.connect("assassins_creed.db")
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS posts")
    cursor.execute("CREATE TABLE posts (id INTEGER PRIMARY KEY, text TEXT, image TEXT, type TEXT)")

    data = [
        # --- ВСІ ІГРИ (13) ---
        (
        "Assassin's Creed I | Наведите для синхронизации... | 1191 год. Альтаир охотится на 9 тамплиеров в Святой Земле.",
        "https://staticctf.akamaized.net/adp/ac1/art.jpg", "game"),
        (
        "Assassin's Creed II | Наведите для синхронизации... | Эцио Аудиторе мстит за семью в Италии эпохи Возрождения.",
        "https://staticctf.akamaized.net/adp/ac2/art.jpg", "game"),
        (
        "AC: Brotherhood | Наведите для синхронизации... | Эцио строит Братство в Риме, сражаясь против Чезаре Борджиа.",
        "https://staticctf.akamaized.net/adp/acb/art.jpg", "game"),
        ("AC: Revelations | Наведите для синхронизации... | Константинополь. Эцио ищет ключи к библиотеке Альтаира.",
         "https://staticctf.akamaized.net/adp/acr/art.jpg", "game"),
        ("AC III | Наведите для синхронизации... | Коннор Кенуэй участвует в Американской революции.",
         "https://staticctf.akamaized.net/adp/ac3/art.jpg", "game"),
        ("AC IV: Black Flag | Наведите для синхронизации... | Золотой век пиратства. Эдвард Кенуэй и Карибское море.",
         "https://staticctf.akamaized.net/adp/ac4/art.jpg", "game"),
        ("AC: Rogue | Наведите для синхронизации... | Шей Кормак предает ассасинов и становится охотником за ними.",
         "https://staticctf.akamaized.net/adp/acro/art.jpg", "game"),
        ("AC: Unity | Наведите для синхронизации... | Арно Дориан в Париже времен Французской революции.",
         "https://staticctf.akamaized.net/adp/acu/art.jpg", "game"),
        ("AC: Syndicate | Наведите для синхронизации... | Близнецы Фрай освобождают промышленный Лондон.",
         "https://staticctf.akamaized.net/adp/acs/art.jpg", "game"),
        ("AC: Origins | Наведите для синхронизации... | Байек из Сивы создает Братство Незримых в Древнем Египте.",
         "https://staticctf.akamaized.net/adp/aco/art.jpg", "game"),
        ("AC: Odyssey | Наведите для синхронизации... | Кассандра в Древней Греции сражается с Культом Космоса.",
         "https://staticctf.akamaized.net/adp/acod/art.jpg", "game"),
        ("AC: Valhalla | Наведите для синхронизации... | Эйвор ведет клан викингов на завоевание Англии.",
         "https://staticctf.akamaized.net/adp/acv/art.jpg", "game"),
        ("AC: Mirage | Наведите для синхронизации... | Басим в Багдаде проходит путь от вора до мастера-ассасина.",
         "https://staticctf.akamaized.net/adp/acm/art.jpg", "game"),

        # --- ПЕРСОНАЖІ (13) ---
        ("Альтаир ибн Ла-Ахад | Наведите для синхронизации... | Легендарный сирийский мастер, реформатор Ордена.",
         "https://w0.peakpx.com/wallpaper/547/147/wallpaper-altair.jpg", "hero"),
        ("Эцио Аудиторе | Наведите для синхронизации... | Великий наставник итальянского Братства эпохи Ренессанса.",
         "https://w0.peakpx.com/wallpaper/77/915/wallpaper-ezio.jpg", "hero"),
        ("Радунхагейду (Коннор) | Наведите для синхронизации... | Защитник свободы коренных народов Америки.",
         "https://w0.peakpx.com/wallpaper/654/321/wallpaper-connor.jpg", "hero"),
        ("Эдвард Кенуэй | Наведите для синхронизации... | Пират, нашедший смысл жизни в Кредо ассасинов.",
         "https://w0.peakpx.com/wallpaper/111/222/wallpaper-edward.jpg", "hero"),
        ("Шей Кормак | Наведите для синхронизации... | Бывший ассасин, ставший самым грозным охотником тамплиеров.",
         "https://w0.peakpx.com/wallpaper/333/444/wallpaper-shay.jpg", "hero"),
        (
        "Арно Дориан | Наведите для синхронизации... | Аристократ, искавший искупления на улицах революционного Парижа.",
        "https://w0.peakpx.com/wallpaper/555/666/wallpaper-arno.jpg", "hero"),
        ("Джейкоб Фрай | Наведите для синхронизации... | Лидер банды 'Грачи', мастер рукопашного боя.",
         "https://w0.peakpx.com/wallpaper/777/888/wallpaper-jacob.jpg", "hero"),
        ("Иви Фрай | Наведите для синхронизации... | Мастер скрытности, посвятившая жизнь поиску частиц Эдема.",
         "https://w0.peakpx.com/wallpaper/888/999/wallpaper-evie.jpg", "hero"),
        ("Байек из Сивы | Наведите для синхронизации... | Последний меджай, основавший Орден Незримых.",
         "https://w0.peakpx.com/wallpaper/999/000/wallpaper-bayek.jpg", "hero"),
        ("Айя (Амунет) | Наведите для синхронизации... | Жена Байека, легендарная убийца Юлия Цезаря.",
         "https://w0.peakpx.com/wallpaper/447/947/wallpaper-aya.jpg", "hero"),
        ("Кассандра | Наведите для синхронизации... | Полубогиня, хранительница Посоха Гермеса Трисмегиста.",
         "https://w0.peakpx.com/wallpaper/121/131/wallpaper-kassandra.jpg", "hero"),
        ("Эйвор | Наведите для синхронизации... | Воительница викингов, союзница Незримых в Англии.",
         "https://w0.peakpx.com/wallpaper/141/151/wallpaper-eivor.jpg", "hero"),
        ("Басим ибн Исхак | Наведите для синхронизации... | Реинкарнация Локи, мастер-ассасин из Багдада.",
         "https://w0.peakpx.com/wallpaper/161/171/wallpaper-basim.jpg", "hero")
    ]

    cursor.executemany("INSERT INTO posts (text, image, type) VALUES (?, ?, ?)", data)
    conn.commit()
    conn.close()
    print("✅ База повністю готова!")


fill_db()