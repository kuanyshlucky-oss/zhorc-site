#!/usr/bin/env python3
"""Генератор статического сайта ЖОРЦ/ЖООО (kk в корне, ru в /ru/)."""
import json, re, os, sys, shutil, html, urllib.parse

SRC = sys.argv[1]   # /mnt/project-files/zhorc-parse
OUT = sys.argv[2]   # output dir
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(SRC, 'zhorc_full.json'), encoding='utf-8'))
PAGES = D['pages']
esc = html.escape

def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\xa0', ' ')).strip()

def page(url_part):
    for p in PAGES:
        u = urllib.parse.unquote(p['url'])
        if u.rstrip('/').endswith(url_part.rstrip('/')):
            return p
    raise KeyError(url_part)

def lines_of(p):
    return [norm(l) for l in p['body_clean'].split('\n') if norm(l)]

# ---------------------------------------------------------------- texts
T = {
 'kk': dict(
   org='ШЖҚ МКК «Жамбыл облыстық оңалту орталығы»', short='ЖООО', name='Жамбыл облыстық оңалту орталығы',
   official='Жамбыл облысы әкімдігі денсаулық сақтау басқармасының ШЖҚ МКК «Жамбыл облыстық оңалту орталығы» ресми сайты',
   a11y='Нашар көретіндерге арналған нұсқа', skip='Мазмұнға өту', menu='Мәзір', home='Басты бет',
   about='Орталық туралы', depts='Бөлімшелер', patients='Пациенттерге', docs='Құжаттар', news='Жаңалықтар', media='Медиа', contacts='Байланыс',
   adult='Ересектерді оңалту бөлімшесі', child='Балаларды оңалту бөлімшесі', med='Медициналық оңалту бөлімшесі',
   hosp='Емдеуге жатқызу үшін қажетті құжаттар', rules='Медициналық оңалтуды көрсету қағидалары', osms='МӘМС', osms_full='Міндетті әлеуметтік медициналық сақтандыру',
   prices='Бағалар тізімі', corp='Корпоративтік құжаттар', anti='Сыбайлас жемқорлыққа қарсы іс-қимыл', proc='Мемлекеттік сатып алулар',
   address='080014, Тараз қ., Ұлтанбаев к-сі, 111', city='Жамбыл облысы, Қазақстан Республикасы', phone_l='Қабылдау бөлмесі', hours_h='Жұмыс уақыты', hours='Дс–Жм 08:00–18:00', lunch='Түскі үзіліс 13:00–14:00', wknd='Сб–Жс демалыс', hours_s='Дс–Жм 08:00–18:00, үзіліс 13:00–14:00', fax_l='Факс', proc_l='Сатып алу бөлімі', mail_l='E-mail',
   useful='Пайдалы сілтемелер', centre='Орталық', more='Толығырақ', all_news='Барлық жаңалықтар', back='Артқа', open_pdf='PDF ашу', nofile='Файл сайтта жоқ',
   bio='Өмірбаяны', head='Меңгеруші', staff='Бөлімше мамандары', beds='төсек',
   hero_h='Қалпына келтіру.<br>Қадам сайын.', hero_l='Ересектер мен балаларға 2 және 3-кезеңдегі медициналық оңалту: неврология, травматология және ортопедия, кардиология.',
   how='Емдеуге қалай жатуға болады', about_depts='Бөлімшелер туралы', hero_pic='Орталық ұжымы',
   st1='пациент 2025 жылы емделді', st2='төсек: 100 ересектерге, 50 балаларға', st3='оңалту бейіні', st4='орталықтың құрылған жылы',
   d_h='Үш бөлімше. Бір мақсат.', d_l='Жоғалған функцияларды қалпына келтіріп, өмір сүру сапасын жақсарту.',
   d1='Инсульттан, жарақаттан, буын мен жүрек операцияларынан кейінгі қалпына келтіру емі.',
   d2='Невролог, педиатр, эрготерапевттер, логопед, психолог және педагог бір команда болып жұмыс істейді.',
   d3='Екі бөлімшенің пациенттеріне физиотерапия, емдік дене шынықтыру және массаж.', physio='Физиобөлім',
   prof='Емдеу бейіндері', p1='Неврология және нейрохирургия', p2='Травматология және ортопедия', p3='Кардиология және кардиохирургия', p4='Постковидті пульмонология',
   both='Ересектер мен балалар', adults_app='Ересектер, амбулаториялық',
   how_l='ТМККК және МӘМС шеңберінде жолдама бойынша емдеу.', step='-қадам',
   s1h='Жолдама алыңыз', s1='Клиникалық диагноз көрсетілген, БГ коды бар ЖООО-ға емдеуге жатқызу жолдамасы.',
   s2h='Құжаттарды жинаңыз', s2='ЖСН-мен жеке куәлік, үзінділер, талдаулар (14 күннен аспайды), ЭКГ, флюорография.',
   s3h='Орталыққа келіңіз', s3='Тараз қ., Ұлтанбаев к-сі, 111. Келмес бұрын қарсы көрсетілімдер тізімін тексеріңіз.',
   full_list='Құжаттардың толық тізбесі', contra='Қарсы көрсетілімдер',
   history='Тарихы', indicators='Көрсеткіштер', mission='Миссия', vision='Болжам', goals='Мақсаты мен міндеттері',
   prices_note='Бағалар тізімі бұрынғы сайтта суреттер түрінде жарияланған. Үлкейту үшін суретті басыңыз.',
   media_h='Бейнематериалдар мен әлеуметтік желілер', media_l='Орталықтың бейнелері мен жаңалықтары біздің әлеуметтік желілерде.',
   videos='Бейнематериалдар', proc_docs='Сатып алу құжаттары (2021)', proc_info='Ақпарат',
   contacts_l='Біз Таразда орналасқанбыз. Қоңырау шалыңыз немесе хат жазыңыз.', addr_h='Мекенжай', branch='2-филиал', branch_addr='Тараз қ., Т. Рысқұлов к-сі, 32 а',
   phones='Телефондар', write='Хат жазу', social='Әлеуметтік желілер', route='Картадан маршрут құру',
   news_l='Орталық пен денсаулық сақтау саласының жаңалықтары.', hosp_l='Құжаттар тізбесі және 2 және 3-кезеңдегі оңалтуға қарсы көрсетілімдер.',
   staff_note='',
   find='Бізді қалай табуға болады', open2gis='2ГИС-те ашу', route2gis='Маршрут құру', gallery='Фотосуреттер',
 ),
 'ru': dict(
   org='ГКП на ПХВ «Жамбылский областной реабилитационный центр»', short='ЖОРЦ', name='Жамбылский областной реабилитационный центр',
   official='Официальный сайт ГКП на ПХВ «Жамбылский областной реабилитационный центр» Управления здравоохранения акимата Жамбылской области',
   a11y='Версия для слабовидящих', skip='Перейти к содержанию', menu='Меню', home='Главная',
   about='О центре', depts='Отделения', patients='Пациентам', docs='Документы', news='Новости', media='Медиа', contacts='Контакты',
   adult='Отделение взрослой реабилитации', child='Отделение детской реабилитации', med='Отделение медицинской реабилитации',
   hosp='Документы для госпитализации', rules='Правила оказания медицинской реабилитации', osms='ОСМС', osms_full='Обязательное социальное медицинское страхование',
   prices='Прейскурант цен', corp='Корпоративные документы', anti='Противодействие коррупции', proc='Государственные закупки',
   address='080014, г. Тараз, ул. Ултанбаева, 111', city='Жамбылская область, Республика Казахстан', phone_l='Приёмная', hours_h='Режим работы', hours='Пн–Пт 08:00–18:00', lunch='Перерыв 13:00–14:00', wknd='Сб–Вс выходной', hours_s='Пн–Пт 08:00–18:00, перерыв 13:00–14:00', fax_l='Факс', proc_l='Отдел закупок', mail_l='E-mail',
   useful='Полезные ссылки', centre='Центр', more='Подробнее', all_news='Все новости', back='Назад', open_pdf='Открыть PDF', nofile='Файла нет на сайте',
   bio='Биография', head='Заведующая', staff='Специалисты отделения', beds='коек',
   hero_h='Восстановление.<br>Шаг за шагом.', hero_l='Медицинская реабилитация 2-го и 3-го этапа для взрослых и детей: неврология, травматология и ортопедия, кардиология.',
   how='Как попасть на лечение', about_depts='Об отделениях', hero_pic='Коллектив центра',
   st1='пациента пролечено в 2025 году', st2='коек: 100 взрослых и 50 детских', st3='профиля реабилитации', st4='год основания центра',
   d_h='Три отделения. Одна цель.', d_l='Восстановить утраченные функции и вернуть качество жизни.',
   d1='Восстановительное лечение после инсульта, травм, операций на суставах и сердце.',
   d2='Неврологи, педиатр, эрготерапевты, логопед, психолог и педагог работают одной командой.',
   d3='Физиотерапия, лечебная физкультура и массаж для пациентов обоих отделений.', physio='Физиоотделение',
   prof='Профили лечения', p1='Неврология и нейрохирургия', p2='Травматология и ортопедия', p3='Кардиология и кардиохирургия', p4='Постковидная пульмонология',
   both='Взрослые и дети', adults_app='Взрослые, амбулаторно',
   how_l='Лечение по направлению в рамках ГОБМП и ОСМС.', step='Шаг ',
   s1h='Получите направление', s1='Направление на госпитализацию в ЖОРЦ с кодом Бюро госпитализации и клиническим диагнозом.',
   s2h='Соберите документы', s2='Удостоверение личности с ИИН, выписки, анализы (не старше 14 дней), ЭКГ, флюорография.',
   s3h='Приезжайте в центр', s3='г. Тараз, ул. Ултанбаева, 111. Перед поездкой проверьте список противопоказаний.',
   full_list='Полный перечень документов', contra='Противопоказания',
   history='История', indicators='Показатели', mission='Миссия', vision='Видение', goals='Цели и задачи',
   prices_note='Прейскурант опубликован на прежнем сайте в виде сканов. Нажмите на изображение, чтобы увеличить.',
   media_h='Видео и социальные сети', media_l='Видео и новости центра — в наших социальных сетях.',
   videos='Видеоматериалы', proc_docs='Документы по закупкам (2021)', proc_info='Информация',
   contacts_l='Мы находимся в Таразе. Позвоните или напишите нам.', addr_h='Адрес', branch='Филиал №2', branch_addr='г. Тараз, ул. Т. Рыскулова, 32 а',
   phones='Телефоны', write='Написать', social='Социальные сети', route='Построить маршрут',
   news_l='Новости центра и здравоохранения.', hosp_l='Перечень документов и противопоказания для реабилитации 2-го и 3-го этапа.',
   staff_note='',
   find='Как нас найти', open2gis='Открыть в 2ГИС', route2gis='Построить маршрут', gallery='Фотографии',
 ),
}

SITE = 'https://kuanyshlucky-oss.github.io/zhorc-site/'
PHONE = '8 (7262) 46-43-66'; PHONE_TEL = '+77262464366'
FAX = '8 (7262) 46-59-43'; PROC_PHONE = '8 (7262) 46-50-32'; MAIL = 'orc-mid@mail.ru'
SOCIAL = [('Instagram', 'https://www.instagram.com/zhoootarazz/'), ('Facebook', 'https://www.facebook.com/zhoootaraz1'),
          ('YouTube', 'https://www.youtube.com/channel/UCTWyTE2_kOsP8qJo_6qOb9Q')]
USEFUL = [('egov.kz', 'https://egov.kz'), ('adilet.zan.kz', 'https://adilet.zan.kz'), ('fms.kz', 'https://fms.kz'),
          ('zdravunion.kz', 'https://zdravunion.kz'), ('enbek.kz', 'https://enbek.kz'), ('akorda.kz', 'https://akorda.kz')]
G = 'https://zhorc.kz/gallery/'
def gq(name): return G + urllib.parse.quote(name)

ANTI_PDF = ['ЕРЕЖЕ.pdf', 'ЭТИКА КОДЕКСІ.pdf', 'Сыбайлас жемқорлыққа қарсы саясат.pdf', 'Сыбайлас жемқорлыққа қарсы СТАНДАРТ.pdf',
            'Сыбайлас жемқорлыққа қарсы НҰСҚАУЛЫҚ.pdf', 'План работы 2026 ГКП ЖОРЦ.PDF', 'Профилактикалық жұмыс жоспары.pdf',
            'Мүдделер қақтығысы саясаты.PDF', 'zhospar.pdf', 'nuskaulyk.pdf', 'Антикор №1.pdf', 'Антикор №2.pdf',
            'Ақпарат №3.pdf', 'Ақпарат №4.pdf', 'Ақпарат №5.pdf']
CORP_PDF = ['Кодекс деловой этики.PDF', 'Кадровая политика.PDF', 'Кодекс корпоративной этики 2026.pdf', 'Стратегический план 2026-2030.pdf',
            'РУС_СОП_Управление медицинской организацией.pdf', 'Лицензия 09.2025.pdf', 'ustav_zhorc2021.pdf', 'strategplan2021.pdf',
            'Стратегический план ЖОРЦ 2021-2025 г.г.pdf', None, 'kodeks-delovoi-etiki.pdf', 'polozhenie-o-politike.pdf',
            'kadrovaya_politika.pdf', None, 'tablicy.pdf', 'instrukcia_o_sohrannosti_tainy.pdf']
PROC_PDF = [('Тендерная документация', 'Tender-dok--zakup-orc.pdf'), ('Протокол итогов 22.11.2021', 'protokol_itogov_22-11-2021.pdf'),
            ('Протокол вскрытия 22.11.2021', 'protokol_vskritija22-11-2021.pdf'), ('Протокол №5, 2021', 'protokol-n5-2021.pdf'),
            ('Объявление ЛС и ИМН, 20.09.2021', 'obv-LC-IMN-20_09_2021.pdf'), ('Протокол №3, 2021', 'protokol-n3-2021.pdf'),
            ('Протокол №2, 2021', 'protokol-n2-2021.pdf')]
PRICE_IMG = ['https://zhorc.kz/gallery_gen/f053d458dc0c0d1d9ecba789b9b02705_fit.jpg', 'https://zhorc.kz/gallery_gen/f3201a8b5fd3396350c12b3e7c8bf882_fit.jpg',
             'https://zhorc.kz/gallery_gen/7c77e7576d7a502ec580120c96941340_fit.jpg', 'https://zhorc.kz/gallery_gen/a942e8ea4c6867e56d22584d0108356b_fit.jpg']
VIDEOS = ['ADILETGov', 'Қызылша (корь)', 'Диспорт', 'Эрготерапияның мақсаты', 'ADILETGov қаз', 'Комплекс Б', 'Емдік дене шынықтыру (ЕДШ)', 'Эрготерапия']


# ---------------------------------------------------------------- фото со старого сайта (zhorc.kz)
Z = 'https://zhorc.kz/'
def zimg(path): return Z + urllib.parse.quote(urllib.parse.unquote(path), safe='/')
STAFF_IMG = {
 'adult': ['gallery_gen/080feb17f8fae8df491bffe0704af275_2400x1602_fit.jpg','gallery_gen/a812f1e0b8c4aba5e4212a6a5a714362_792x1188_fit.jpg','gallery/dzhalilov-ts1685422064.jpg','gallery_gen/90e932649c52281e3bdba5f20d78e385_792x758_fit.jpeg','gallery_gen/37050d0a87a7083d219837ca40db9d0c_648x864_fit.jpeg','gallery_gen/4b0e12c945ba94ed63bad15d3a65a281_600x800_fit.jpeg','gallery_gen/3a252b2f85d70ae6db892a941117aed9_fit.jpeg','gallery_gen/40f707dfbb8a97a5a06158126862bc73_792x1188_fit.jpg','gallery_gen/1986844a2b301571e8f87ba5af865d6d_984x656_fit.jpg','gallery_gen/46bafe4263d7cf9ae559f8993bfde6e9_720x960_fit.jpg','gallery_gen/f75dcc3fb89072ac59c27e7c05b48870_432x850_fit.jpeg'],
 'child': ['gallery_gen/96a8bb181be0631941a14b492fa5574c_fit.jpeg','gallery_gen/428b54ee0bc255ac45196e9c33acb437_fit.jpg','gallery/kumargalieva-ts1685427067.jpg','gallery_gen/cd3990e36cc0213317166eba08910408_696x928_fit.jpeg','gallery_gen/60b2813423ca1e69004661f6ce39165e_984x656_fit.jpg','gallery_gen/c69bb3c5d2479ad3e17c858971552867_984x656_fit.jpg','gallery_gen/93f1455b587448fa8685fcc8c66057cb_fit.jpeg','gallery_gen/97a7c3abe4425b3405bf73a04332a25c_744x970_fit.jpg','gallery_gen/580f9d710e37a4d9ae185b801b5eb5a3_674x924_fit.jpg','gallery_gen/8d3a20e9947bbbe6f990eafc55728753_744x1164_fit.jpg'],
 'med': ['gallery_gen/dcbafc0993a44cf3025ab0dae2b1d419_768x1024_fit.jpg','gallery_gen/064ca306c8f186920a78237d4c2e57f9_1008x672_fit.jpg','gallery_gen/04dfbf3b9aa010d6f779c03444cfcd85_960x768_fit.jpg','gallery_gen/0ecad5d267ac1271b5d3e06ca1a104ed_720x964_fit.jpg','gallery/usmanova-ts1698048577.jpg'],
}
HERO_IMG = 'gallery_gen/14c2a03b279e47646360e40ebb1c727b_1546x1032_fit.jpg'
ABOUT_IMG = ['gallery/image3-ts1684318103.jpg','gallery/image1-ts1684812895.jpg','gallery_gen/768422f71de3896f96620a8e97437e83_1080x720_fit.jpg','gallery_gen/c46b7fdce7ddb0001c42ba24453f73df_1080x720_fit.jpg']
NEWS_IMG = {
 1: ['gallery/спид картинка.jpg'], 2: ['gallery_gen/9476380b91e5b2862879cf9d15e3e711_fit.jpg'], 3: ['gallery/фомс мәмс.png'],
 4: ['gallery/qalqan.jpg'], 5: ['gallery/СПП.jpg'], 6: ['gallery/КР конституция.jpg'],
 7: ['gallery_gen/1870087899ac9c013f94275df86cff1f_fit.jpg','gallery_gen/9b9cf5fb4c7e67db36e99fe74d0bce4a_fit.jpg','gallery_gen/d402aefc91588754949fa06eb471b4a7_fit.jpg','gallery_gen/1b8cb2f94a23c65bb9c8320a01877be9_fit.jpg','gallery_gen/be4f29c7d21e4c7de59618daa1838585_fit.jpg'],
 14: ['gallery_gen/a67d5f66bec6a4a0ed0189271bef602e_fit.jpg','gallery_gen/504e54a055bcfda512aab073b5f49d6c_fit.jpg','gallery_gen/82bbf30ddad8833373366e9ff2e9d2e4_fit.jpg'],
 19: ['gallery_gen/4882d875e2ebd13253fcc89ab0d489ac_fit.jpg','gallery_gen/622e09772f7e08f25573e4a584b028fd_fit.jpg','gallery_gen/7943183bff1913ade2ba42bbd1a015bb_fit.jpg','gallery_gen/176690b88cf7026dbe248ff5f257274f_fit.jpg','gallery_gen/9f1ddfadc72fa4157f0abfa62afcf4ab_fit.jpg','gallery_gen/ac17389465a6d042ab1930d30517f2dd_fit.jpg'],
 20: ['gallery_gen/bcb5d17b3847f3541ab86b2864854d10_fit.jpg'], 26: ['gallery_gen/dd2e67a7de24ff26e2727a7cc65830ea_fit.jpg'],
 28: ['gallery_gen/ba13417956cafac03ddbee098ddde239_fit.jpg','gallery_gen/2feb6d0e14a009b42de8eabf955dadab_fit.jpg'],
 31: ['gallery_gen/f1d75e38f9621f50dcb73c713c058bcc_fit.jpg','gallery_gen/369a40d5237528f21315b8e028715e76_fit.jpg'],
 33: ['gallery_gen/159d5c835e52ee7d10c470a9d44503fc_fit.png'],
}
LINKS = [  # «Полезные ссылки» со старого сайта: логотип, kk-ссылка, ru-ссылка, подпись
 ('gallery_gen/5112c0771bd39e4cbc458e24e2d8bf48_fit.png', 'https://egov.kz/cms/kk', 'https://egov.kz/cms/ru', 'egov.kz'),
 ('gallery_gen/72f4f4faf51851f4f5981fd1ab24c480_fit.png', 'https://adilet.zan.kz/kaz/', 'https://adilet.zan.kz/rus/', 'adilet.zan.kz'),
 ('gallery_gen/daab7963b63da0c7e1f3f63fe9bf4f51_fit.jpg', 'https://fms.kz/kz/', 'https://fms.kz/', 'fms.kz'),
 ('gallery/zdravunion-removebg-preview-ts1686716610.png', 'https://zdravunion.kz/', 'https://zdravunion.kz/', 'zdravunion.kz'),
 ('gallery_gen/d7b948f71cb9748586f74804eb84532a_fit.png', 'https://www.enbek.kz/kk', 'https://www.enbek.kz/ru', 'enbek.kz'),
 ('gallery_gen/c257aee79af3b2837c5fa452467288bf_fit.png', 'https://nazarbayev.kz/', 'https://nazarbayev.kz/', 'nazarbayev.kz'),
 ('gallery_gen/f3872db66e727348889d46a8c9a49166_fit.png', 'https://www.akorda.kz/kz', 'https://www.akorda.kz/ru', 'akorda.kz'),
]
GIS_FIRM = 'https://2gis.kz/taraz/firm/70000001054807722'
GIS_ROUTE = 'https://2gis.kz/taraz/directions/points/%7C71.41495%2C42.877846%3B70000001054807722'
GIS_WIDGET = 'https://widgets.2gis.com/widget?type=firmsonmap&amp;options=%7B%22pos%22%3A%7B%22lat%22%3A42.877846%2C%22lon%22%3A71.41495%2C%22zoom%22%3A16%7D%2C%22opt%22%3A%7B%22city%22%3A%22taraz%22%7D%2C%22org%22%3A%2270000001054807722%22%7D'

# ---------------------------------------------------------------- helpers
URL_RE = re.compile(r'(https?://[^\s<>"«»]+)')
def linkify(text):
    out, pos = [], 0
    for m in URL_RE.finditer(text):
        out.append(esc(text[pos:m.start()]))
        u = m.group(1).rstrip('.,;)')
        tail = m.group(1)[len(u):]
        out.append(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(u)}</a>{esc(tail)}')
        pos = m.end()
    out.append(esc(text[pos:]))
    return ''.join(out)

ABBRS = set("ОСМС МӘМС ЖОРЦ ЖООО ГОБМП ТМККК ВИЧ АПП РК ҚР КТ МРТ ЭКГ ЛФК ЕДШ ИИН ЖСН БГ ЛС ИМН СОП СОР ГКП ПХВ ШЖҚ МКК СПИД ЖПД ВОП ДСМ СМАД ОАК ОАМ АЕК ЖБО НСГ ЭЭГ УЗИ УЗД ДЦП ОРЗ ЖИА".split())
def sentence(s):
    """Слова КАПСОМ → строчные (кроме аббревиатур), первая буква заглавная."""
    letters = [c for c in s if c.isalpha()]
    if not letters or sum(c.isupper() for c in letters) / len(letters) < 0.4:
        return s
    def fix(m):
        w = m.group(0)
        return w if (w in ABBRS or w in ('I', 'II', 'III', 'IV', 'V')) else w.lower()
    out = re.sub(r'[^\W\d_]+', lambda m: fix(m) if m.group(0).isupper() else m.group(0), s)
    for i, c in enumerate(out):
        if c.isalpha():
            return out[:i] + c.upper() + out[i + 1:]
    return out

def is_heading(l):
    letters = [c for c in l if c.isalpha()]
    return (len(l) < 140 and len(letters) > 3 and sum(c.isupper() for c in letters) / len(letters) > 0.8
            and not l.startswith('http'))

def prose(lines):
    """Строки текста → HTML: заголовки (CAPS), списки (* или •), абзацы."""
    out, ul = [], False
    for l in lines:
        item = re.match(r'^[\*•·\-–]\s+(.*)', l)
        if item:
            if not ul: out.append('<ul>'); ul = True
            out.append(f'<li>{linkify(item.group(1))}</li>')
            continue
        if ul: out.append('</ul>'); ul = False
        if is_heading(l):
            out.append(f'<h3>{linkify(sentence(l))}</h3>')
        elif l.endswith(':') and len(l) < 90:
            out.append(f'<h3>{linkify(l)}</h3>')
        else:
            out.append(f'<p>{linkify(l)}</p>')
    if ul: out.append('</ul>')
    return '\n'.join(out)

def cap(s):
    return s[:1].upper() + s[1:]

def initials(name):
    parts = name.split()
    return (parts[0][:1] + (parts[1][:1] if len(parts) > 1 else '')).upper()

ICON = {
 'eye': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
 'burger': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 'brain': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0066CC" stroke-width="1.6" aria-hidden="true"><path d="M12 4a5 5 0 0 0-5 5c0 2 1 3 1 5v2h8v-2c0-2 1-3 1-5a5 5 0 0 0-5-5z"/><path d="M9 20h6"/></svg>',
 'bone': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0066CC" stroke-width="1.6" aria-hidden="true"><path d="M8 3v6l-2 3v9M16 3v6l2 3v9"/><path d="M8 9h8"/></svg>',
 'heart': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0066CC" stroke-width="1.6" aria-hidden="true"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/></svg>',
 'lung': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0066CC" stroke-width="1.6" aria-hidden="true"><path d="M12 3v8M12 11c-2 0-6 2-6 7 0 1.5 1 2 2 2s2-1 2-3v-4M12 11c2 0 6 2 6 7 0 1.5-1 2-2 2s-2-1-2-3v-4"/></svg>',
}

# ---------------------------------------------------------------- layout
SLUGS = ['index', 'about', 'adult', 'children', 'medrehab', 'hospitalization', 'rules', 'osms', 'prices',
         'documents', 'anticorruption', 'procurement', 'media', 'news', 'contacts']

def layout(lang, slug, title, body, depth=0, alt_slug=None):
    t = T[lang]
    up = '../' * depth
    root = up + ('../' if lang == 'ru' else '')          # к корню сайта (assets)
    here = up                                            # к корню текущего языка
    alt = alt_slug or slug
    if lang == 'kk':
        other = up + 'ru/' + alt + '.html'
        lang_sw = f'<span>ҚАЗ</span><a href="{other}" lang="ru" hreflang="ru">РУС</a>'
    else:
        other = up + '../' + alt + '.html'
        lang_sw = f'<a href="{other}" lang="kk" hreflang="kk">ҚАЗ</a><span>РУС</span>'
    h = lambda s: here + s + '.html'
    menu = f'''
<ul class="menu" id="menu">
  <li><a href="{h('about')}">{t['about']}</a></li>
  <li><a href="{h('index')}#departments">{t['depts']}</a>
    <ul class="sub"><li><a href="{h('adult')}">{t['adult']}</a></li><li><a href="{h('children')}">{t['child']}</a></li><li><a href="{h('medrehab')}">{t['med']}</a></li></ul></li>
  <li><a href="{h('hospitalization')}">{t['patients']}</a>
    <ul class="sub"><li><a href="{h('hospitalization')}">{t['hosp']}</a></li><li><a href="{h('rules')}">{t['rules']}</a></li><li><a href="{h('osms')}">{t['osms_full']}</a></li><li><a href="{h('prices')}">{t['prices']}</a></li></ul></li>
  <li><a href="{h('documents')}">{t['docs']}</a>
    <ul class="sub"><li><a href="{h('documents')}">{t['corp']}</a></li><li><a href="{h('anticorruption')}">{t['anti']}</a></li><li><a href="{h('procurement')}">{t['proc']}</a></li></ul></li>
  <li><a href="{h('news')}">{t['news']}</a></li>
  <li><a href="{h('media')}">{t['media']}</a></li>
  <li><a href="{h('contacts')}">{t['contacts']}</a></li>
</ul>'''
    foot = f'''
<footer class="footer">
  <div class="wrap cols">
    <div><b>{t['contacts']}</b><span>{t['address']}</span><span>{t['phone_l']}: <a href="tel:{PHONE_TEL}">{PHONE}</a></span><span>{t['hours_s']}</span><span>{t['fax_l']}: {FAX}</span><span>{t['proc_l']}: {PROC_PHONE}</span><a href="mailto:{MAIL}">{MAIL}</a></div>
    <div><b>{t['patients']}</b><a href="{h('hospitalization')}">{t['hosp']}</a><a href="{h('rules')}">{t['rules']}</a><a href="{h('osms')}">{t['osms_full']}</a><a href="{h('prices')}">{t['prices']}</a></div>
    <div><b>{t['centre']}</b><a href="{h('about')}">{t['about']}</a><a href="{h('documents')}">{t['corp']}</a><a href="{h('anticorruption')}">{t['anti']}</a><a href="{h('procurement')}">{t['proc']}</a><a href="{h('media')}">{t['media']}</a></div>
    <div><b>{t['useful']}</b>{''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in USEFUL)}</div>
  </div>
  <div class="wrap bottom"><span>© 1996–2026 {t['org']}</span><button class="a11y-link" type="button" data-a11y aria-pressed="false">{ICON['eye']} {t['a11y']}</button><span class="soc">{''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOCIAL)}</span></div>
</footer>'''
    slides = ''.join(f'<a class="lk" href="{(k if lang == "kk" else r)}" target="_blank" rel="noopener"><span class="lk-logo"><img src="{zimg(img)}" alt="{cap_}" loading="lazy"></span><span class="lk-cap">{cap_} ↗</span></a>' for img, k, r, cap_ in LINKS)
    prev_l, next_l = ('Алдыңғы', 'Келесі') if lang == 'kk' else ('Назад', 'Вперёд')
    linksblock = f'''<section class="links-sec" aria-label="{t['useful']}"><div class="wrap">
  <div class="map-head"><h2 class="h2" style="font-size:32px">{t['useful']}</h2>
  <div class="car-nav"><button type="button" class="car-btn" data-car="-1" aria-label="{prev_l}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="car-btn" data-car="1" aria-label="{next_l}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div></div>
  <div class="car" id="car" tabindex="0">{slides}</div>
  <div class="car-dots" aria-hidden="true"></div>
</div></section>'''
    mapblock = f'''<section class="map-sec"><div class="wrap">
  <div class="map-head"><div><h2 class="h2" style="font-size:32px">{t['find']}</h2><p class="muted" style="margin-top:6px">{t['address']} · <a href="tel:{PHONE_TEL}">{PHONE}</a><br>{t['hours_s']}</p></div>
  <div class="btns"><a class="btn" href="{GIS_FIRM}" target="_blank" rel="noopener">{t['open2gis']}</a><a class="btn ghost" href="{GIS_ROUTE}" target="_blank" rel="noopener">{t['route2gis']} ›</a></div></div>
  <div class="map"><iframe title="{t['find']} — 2ГИС" loading="lazy" src="{GIS_WIDGET}"></iframe></div>
</div></section>'''
    full_title = esc(title) + (' — ' + t['short'] if slug != 'index' else '')
    page_path = slug + '.html' if slug != 'index' else ''
    url_kk = SITE + (alt + '.html' if alt != 'index' else '')
    url_ru = SITE + 'ru/' + (alt + '.html' if alt != 'index' else '')
    canon = url_kk if lang == 'kk' else url_ru
    d = ''
    for m in list(re.finditer(r'<p( class="lead")[^>]*>(.*?)</p>', body, re.S)) + list(re.finditer(r'<p()[^>]*>(.*?)</p>', body, re.S)):
        c = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))).strip()
        if len(c) >= 40: d = c; break
    if len(d) < 40: d = (t['name'] + '. ' + t['hero_l']) if not d else d + ' ' + t['name'] + '.'
    desc = esc(d[:157] + '…' if len(d) > 160 else d)
    im = re.search(r'<img[^>]+src="(https://[^"]+)"', body)
    og_img = im.group(1) if im and 'ytimg' not in im.group(1) else zimg(HERO_IMG)
    ld = ''
    if slug in ('index', 'contacts'):
        import json as _j
        ld = '<script type="application/ld+json">' + _j.dumps({
            '@context': 'https://schema.org', '@type': 'MedicalClinic', 'name': t['name'], 'url': canon,
            'logo': zimg('gallery_gen/8ee96cbe4fb187ec7369d28acab134cf_182x152_fit.jpg'), 'image': zimg(HERO_IMG),
            'telephone': '+77262464366', 'email': MAIL, 'medicalSpecialty': ['PhysicalTherapy', 'Neurologic'],
            'address': {'@type': 'PostalAddress', 'streetAddress': 'ул. Ултанбаева, 111' if lang == 'ru' else 'Ұлтанбаев к-сі, 111',
                        'addressLocality': 'Тараз', 'postalCode': '080014', 'addressCountry': 'KZ'},
            'geo': {'@type': 'GeoCoordinates', 'latitude': 42.877846, 'longitude': 71.41495},
            'openingHours': 'Mo-Fr 08:00-18:00', 'sameAs': [u for _, u in SOCIAL]}, ensure_ascii=False) + '</script>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="kk" href="{url_kk}"><link rel="alternate" hreflang="ru" href="{url_ru}"><link rel="alternate" hreflang="x-default" href="{url_kk}">
<meta property="og:type" content="{'article' if slug.startswith('news/') else 'website'}">
<meta property="og:site_name" content="{esc(t['name'])}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="{'kk_KZ' if lang == 'kk' else 'ru_RU'}">
<meta name="twitter:card" content="summary_large_image">
{ld}
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/png" sizes="120x120" href="https://zhorc.kz/gallery/favicons/favicon-120x120.png">
<link rel="apple-touch-icon" sizes="180x180" href="https://zhorc.kz/gallery/favicons/favicon-180x180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css?v=25">
<script>try{{if(localStorage.getItem('a11y')==='1')document.documentElement.classList.add('a11y')}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="header"><nav class="wrap nav" aria-label="{t['menu']}">
  <a class="brand" href="{h('index')}"><img class="brand-logo" src="https://zhorc.kz/gallery_gen/8ee96cbe4fb187ec7369d28acab134cf_182x152_fit.jpg" alt="{t['short']}" width="62" height="52"></a>
  {menu}
  <div class="nav-tools">
    <a class="nav-phone" href="tel:{PHONE_TEL}">{PHONE}</a>
    <button type="button" class="icon-btn" data-search aria-label="{'Сайттан іздеу' if lang == 'kk' else 'Поиск по сайту'}" title="{'Сайттан іздеу' if lang == 'kk' else 'Поиск по сайту'}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></button>
    <span class="seg" role="group" aria-label="Тіл / Язык">{lang_sw}</span>
  </div>
  <button class="burger" type="button" data-burger aria-controls="menu" aria-expanded="false" aria-label="{t['menu']}">{ICON['burger']}</button>
</nav></header>
<main id="main">
{body}
</main>
{linksblock}
{mapblock}
{foot}
<button type="button" class="a11y-fab" data-a11y aria-pressed="false" aria-label="{t['a11y']}" title="{t['a11y']}"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4" r="2"/><path d="M4 8l8 1.5L20 8"/><path d="M12 9.5V14"/><path d="M9 21l3-7 3 7"/></svg><span class="a11y-fab-t">{t['a11y']}</span></button>
<dialog class="sdlg" data-here="{here}" data-idx="{root}assets/search-{lang}.json" aria-label="{'Сайттан іздеу' if lang == 'kk' else 'Поиск по сайту'}"><div class="sdlg-in"><label class="pr-search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input type="search" placeholder="{'Іздеу: бөлімше, баға, құжат…' if lang == 'kk' else 'Поиск: отделение, цены, документы…'}" data-sq></label><button type="button" class="pm-close" data-sclose aria-label="×">×</button><ul class="sres" data-empty="{'Ештеңе табылмады' if lang == 'kk' else 'Ничего не найдено'}"></ul></div></dialog>
<script src="{root}assets/app.js?v=17"></script>
</body>
</html>'''

def page_head(lang, title, lead='', depth=0, crumbs=None):
    t = T[lang]; up = '../' * depth
    cr = f'<a href="{up}index.html">{t["home"]}</a>'
    for name, href in (crumbs or []):
        cr += f' <span aria-hidden="true">›</span> <a href="{href}">{esc(name)}</a>'
    return f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs" aria-label="breadcrumbs">{cr}</nav>
  <h1 class="h-page">{esc(title)}</h1>
  {f'<p class="lead">{esc(lead)}</p>' if lead else ''}
</div></section>'''

# ---------------------------------------------------------------- content
def news_items(lang):
    """kk и ru новости идут параллельными списками в одном порядке."""
    pre = 'https://zhorc.kz/ru/Жаңалықтар/' if lang == 'ru' else 'https://zhorc.kz/Жаңалықтар/'
    items = []
    for p in PAGES:
        u = urllib.parse.unquote(p['url'])
        if u.startswith(pre) and u != pre:
            slugtxt = u[len(pre):].strip('/')
            lines = lines_of(p)
            # текст после «‹ Назад»/«‹ Артқа»
            for i, l in enumerate(lines):
                if l.startswith('‹'):
                    lines = lines[i + 1:]; break
            title = next((v for k, v in TITLES.items() if slugtxt.startswith(k)), None) or fix_title(slugtxt)
            items.append(dict(title=title, lines=lines))
    return items


TITLES = {
 '1-декабря-Всемирный-день-борьбы-со-СПИДом': '1 декабря — Всемирный день борьбы со СПИДом',
 '1-желтоқсан-СПИД-ке-қарсы-Халықаралық-күрес-күні': '1 желтоқсан — СПИД-ке қарсы Халықаралық күрес күні',
 'Как-правильно-подать-заявление-на-возврат-ошибочно-уплаченных-платежей-ОСМС': 'Как правильно подать заявление на возврат ошибочно уплаченных платежей ОСМС?',
 'МӘМС-ке-қате-төленген-жарналарды-қайтаруға-өтінішті-қалай-дұрыс-беру-керек': 'МӘМС-ке қате төленген жарналарды қайтаруға өтінішті қалай дұрыс беру керек?',
 'Новая-Конституция-путь-новых-возможностей': 'Новая Конституция — путь новых возможностей',
 'Жаңа-Конституция-жаңа-мүмкіндіктер-жолы': 'Жаңа Конституция — жаңа мүмкіндіктер жолы',
 'ГЛАВОЙ-ГОСУДАРСТВА-ПОДПИСАН-ЗАКОН-ОБ-УСИЛЕНИИ-ПРАВОВОЙ-ЗАЩИТЫ-МЕДИЦИНСКИХ-РАБОТНИКОВ': 'Главой государства подписан закон об усилении правовой защиты медицинских работников',
 'МЕМЛЕКЕТ-БАСШЫСЫ-МЕДИЦИНА-ҚЫЗМЕТКЕРЛЕРІН-ҚҰҚЫҚТЫҚ-ҚОРҒАУДЫ-КҮШЕЙТУ-ТУРАЛЫ-ЗАҢҒА-ҚОЛ-ҚОЙДЫ': 'Мемлекет басшысы медицина қызметкерлерін құқықтық қорғауды күшейту туралы заңға қол қойды',
 'мобильное-приложение-AdiletGov': 'Запущено мобильное приложение AdiletGov',
 'Неделе-безопасности-лекарственной-терапии': 'Неделя безопасности лекарственной терапии',
 'Дәрілік-терапияның-қауіпсіздігі-апталығына': 'Дәрілік терапияның қауіпсіздігі апталығы',
 '29-сентября-Всемирный-день-сердца': '29 сентября — Всемирный день сердца',
 '29-сентября-Всемирный-день-сердца-1': '29 сентября — Всемирный день сердца',
 '29-қыркүйек-Дүниежүзілік-жүрек-күні': '29 қыркүйек — Дүниежүзілік жүрек күні',
 '29-қыркүйек-Дүниежүзілік-жүрек-күні-1': '29 қыркүйек — Дүниежүзілік жүрек күні',
 'результаты-внутреннего-анализа-коррупционных-проявлений': 'Результаты внутреннего анализа коррупционных проявлений',
 'сыбайлас-жемқорлық-тәекелдеріне-жүргізілген-ішкі-талдау-нәтижелері': 'Сыбайлас жемқорлық тәуекелдеріне жүргізілген ішкі талдау нәтижелері',
 'ЭКОСИСТЕМА-E-DENSAULYQ-УДОБСТВО-И-ДОСТУПНОСТЬ-УСЛУГ-ДЛЯ-ПАЦИЕНТОВ': 'Экосистема E-Densaulyq: удобство и доступность услуг для пациентов',
 'E-DENSAULYQ-ЭКОЖҮЙЕСІ-ПАЦИЕНТТЕРГЕ-ҚЫЗМЕТ-КӨРСЕТУДІҢ-ЫҢҒАЙЛЫЛЫҒЫ-МЕН-ҚОЛЖЕТІМДІЛІГІ': 'E-Densaulyq экожүйесі: пациенттерге қызмет көрсетудің ыңғайлылығы мен қолжетімділігі',
 'Президент-Касым-Жомарт-Токаев-в-интервью-газете-Ана-тілі-Максатым-укрепление-экономики-и-суверенитета-ра': 'Интервью Президента Касым-Жомарта Токаева газете «Ана тілі»: «Моя цель — укрепление экономики и суверенитета»',
 'Президентіміз-Қасым-Жомарт-Тоқаев-Мақсатым-экономиканы-және-Егемендікті-нығайту-атты-Ана-тілі-газетіне-б': 'Президент Қасым-Жомарт Тоқаевтың «Ана тілі» газетіне сұхбаты: «Мақсатым — экономиканы және Егемендікті нығайту»',
 'Бас-дәрігерлердің-емдеу-работе-жөніндегі-орынбасарларының-қатысуымен-семинар': 'Бас дәрігерлердің емдеу жұмысы жөніндегі орынбасарларының қатысуымен семинар',
 'EgovKzBot2-0': 'EgovKzBot 2.0',
 'В-Жамбылском-областном-реабилитационном-центре-проведена-профилактическая-работа-против-кори-больным-раз': 'В центре проведена профилактическая работа против кори',
 'Жамбыл-облыстық-оңалту-орталығында-қызылша-ауруына-қарсы-алдын-алу-жүмыстары-жүргізіліпнауқастарға-ауру-': 'Орталықта қызылшаның алдын алу жұмыстары жүргізілді',
 '29-октября-Всемирный-день-борьбы-с-инсультом': '29 октября — Всемирный день борьбы с инсультом',
 '29-қазан-Дүниежүзілік-инсультпен-күрес-күні': '29 қазан — Дүниежүзілік инсультпен күрес күні',
 '29-октября-День-общенационального-траура': '29 октября — День общенационального траура',
 '29-қазан-Жалпыұлттық-аза-тұту-күні': '29 қазан — Жалпыұлттық аза тұту күні',
 '10-октября-Всемирный-день-психического-здоровья': '10 октября — Всемирный день психического здоровья',
 '10-қазан-Дүниежүзілік-психикалық-денсаулық-күні': '10 қазан — Дүниежүзілік психикалық денсаулық күні',
 'В-преддверии-1-октября-Международный-День-пожилых-людей': 'В преддверии 1 октября — Международного дня пожилых людей',
 '1-қазан-Халықаралық-қарттар-күні-қарсаңында': '1 қазан — Халықаралық қарттар күні қарсаңында',
 'Мәслихат-депутаттарынының-жұмыс-сапары': 'Мәслихат депутаттарының жұмыс сапары',
}
def fix_title(slugtxt):
    t = slugtxt.replace('-', ' ')
    t = re.sub(r'\s+1$', '', t)
    t = sentence(t)
    return t[:1].upper() + t[1:]

def news_gallery(i):
    im = NEWS_IMG.get(i + 1, [])
    return ('<div class="gallery">' + ''.join(f'<a href="{zimg(x)}" target="_blank" rel="noopener"><img src="{zimg(x)}" alt="" loading="lazy"></a>' for x in im) + '</div>') if im else ''

def cover(i):
    im = NEWS_IMG.get(i + 1)
    return f'<div class="cover"><img src="{zimg(im[0])}" alt="" loading="lazy"></div>' if im else ''

DATES = {0: '01.12.2026', 1: '01.10.2026', 2: '25.05.2026', 3: '21.04.2026', 4: '11.03.2026', 5: '09.02.2026'}

def excerpt(lines, n=150):
    txt = ' '.join(l for l in lines if not is_heading(l))
    return (txt[:n].rsplit(' ', 1)[0] + '…') if len(txt) > n else txt

def staff_from(p, fix_role=None):
    heads = [norm(h) for h in (__import__("ast").literal_eval(p["headings"]) if isinstance(p['headings'], str) else p['headings'])][1:-1]
    lines = lines_of(p)
    heads = [h for h in heads if len(h.split()) >= 2]       # только ФИО, не должности
    idx, start = [], 0
    for h in heads:
        for i in range(start, len(lines)):
            if lines[i].lower() == h.lower():
                idx.append(i); start = i + 1; break
    people = []
    for k, i in enumerate(idx):
        end = idx[k + 1] if k + 1 < len(idx) else len(lines)
        name = lines[i].title() if lines[i].isupper() else lines[i]
        role = lines[i + 1] if i + 1 < end else ''
        bio = lines[i + 2:end]
        people.append(dict(name=name, role=role, bio=bio))
    return people

def bio_html(lines):
    out, ul = [], False
    for l in lines:
        l = re.sub(r'^[-–—]\s*', '', l)
        if re.search(r'(курстар|курсам|біліктілікті арттыру).*:?$', l, re.I) and len(l) < 120:
            if ul: out.append('</ul>'); ul = False
            out.append(f'<p><b>{esc(l)}</b></p>'); continue
        if l.startswith('«') or l.startswith('"') or re.match(r'^\d{1,2}[.\-]\d{1,2}', l):
            if not ul: out.append('<ul>'); ul = True
            out.append(f'<li>{esc(l)}</li>'); continue
        if ul: out.append('</ul>'); ul = False
        out.append(f'<p>{esc(l)}</p>')
    if ul: out.append('</ul>')
    return ''.join(out)

SVG = lambda d: f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
PI = {
 'exp': SVG('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'cat': SVG('<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/>'),
 'deg': SVG('<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/>'),
 'award': SVG('<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>'),
 'edu': SVG('<path d="M4 19V5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M8 7h7"/>'),
 'bio': SVG('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>'),
 'course': SVG('<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 01-2 2H6a2 2 0 01-2-2V5a2 2 0 012-2h9"/>'),
}

def person_modal(lang, name, role, photo, bio, is_head):
    txt = ' '.join(bio)
    kk = lang == 'kk'
    facts = []
    m = re.search(r'(?:Опыт работы|стаж[а-я]*|еңбек өтілі|жұмыс өтілі|жұмыс тәжірибесі|тәжірибесі)[^0-9]{0,25}(\d{1,2})', txt, re.I) or \
        re.search(r'(\d{1,2})\s*(?:лет|года|год|жыл)', txt)
    if m:
        facts.append(('exp', (f'{m.group(1)} жыл' if kk else f'{m.group(1)} лет'), 'Еңбек өтілі' if kk else 'Стаж'))
    if re.search(r'выс[шщ]\w* категори|жоғары санат', txt, re.I):
        facts.append(('cat', 'Жоғары' if kk else 'Высшая', 'Санат' if kk else 'Категория'))
    elif re.search(r'перв\w* категори|бірінші санат', txt, re.I):
        facts.append(('cat', 'Бірінші' if kk else 'Первая', 'Санат' if kk else 'Категория'))
    elif re.search(r'втор\w* категори|екінші санат', txt, re.I):
        facts.append(('cat', 'Екінші' if kk else 'Вторая', 'Санат' if kk else 'Категория'))
    if re.search(r'кандидат медицин|медицина ғылымдарының кандидаты|PhD', txt, re.I):
        facts.append(('deg', 'к.м.н.' if not kk else 'м.ғ.к.', 'Ғылыми дәреже' if kk else 'Учёная степень'))
    if re.search(r'награжд|медал|грамот|марапатт|алғыс хат|төсбелгі|Алтын дәрігер|Отличник', txt, re.I):
        facts.append(('award', 'Бар' if kk else 'Есть', 'Марапаттар' if kk else 'Награды'))
    # split bio into prose and course list
    prose_l, courses = [], []
    in_courses = False
    for l in bio:
        l = re.sub(r'^[-–—•]\s*', '', l).strip()
        if not l:
            continue
        if re.search(r'(курстар|курсам|курсы|біліктілікті арттыр|повышени\w* квалификац).{0,40}:\s*$', l, re.I) and len(l) < 140:
            in_courses = True; continue
        if in_courses or l.startswith('«') or re.match(r'^\d{1,2}[.\-]\d{1,2}', l):
            courses.append(l); continue
        prose_l.append(l)
    edu = ''
    for sent in re.split(r'(?<=[.!])\s+', ' '.join(prose_l)):
        if re.search(r'Окончил|окончил|бітірген|бітірді|Выпускни|түлегі', sent):
            edu = sent.strip(); break
    head = 'Бөлімше меңгерушісі' if kk else 'Заведующая отделением'
    ph = f'<img src="{photo}" alt="{esc(name)}">' if photo else f'<span>{esc(initials(name))}</span>'
    chips = ''.join(f'<div class="pm-fact"><span class="pm-ic">{PI[k]}</span><div><b>{esc(v)}</b><small>{esc(lab)}</small></div></div>' for k, v, lab in facts)
    out = [f'<div class="pm-head"><div class="pm-photo">{ph}</div><div class="pm-id">'
           + (f'<span class="head-badge">{head}</span>' if is_head else '')
           + f'<h2>{esc(name)}</h2><p class="pm-role">{esc(role)}</p></div></div>']
    if chips:
        out.append(f'<div class="pm-facts">{chips}</div>')
    if edu:
        out.append(f'<section class="pm-sec"><h3><span class="pm-ic">{PI["edu"]}</span>{"Білімі" if kk else "Образование"}</h3><p>{esc(edu)}</p></section>')
    if prose_l:
        ps = ''.join(f'<p>{esc(cap(x))}</p>' for x in prose_l)
        out.append(f'<section class="pm-sec"><h3><span class="pm-ic">{PI["bio"]}</span>{"Өмірбаяны" if kk else "Биография"}</h3>{ps}</section>')
    if courses:
        li = ''.join(f'<li>{PI["course"]}<span>{esc(x)}</span></li>' for x in courses)
        out.append(f'<section class="pm-sec"><h3><span class="pm-ic">{PI["deg"]}</span>{"Біліктілікті арттыру" if kk else "Повышение квалификации"}</h3><ul class="pm-courses">{li}</ul></section>')
    if not bio:
        out.append(f'<p class="muted">{"Өмірбаяны жақында қосылады." if kk else "Биография скоро появится."}</p>')
    return ''.join(out)

def prices_page(lang, t):
    import importlib.util
    spec = importlib.util.spec_from_file_location('prices_data', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prices_data.py'))
    P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    kk = lang == 'kk'; li = 1 if kk else 0
    tg = '₸'
    fmt = lambda v: f'{v:,}'.replace(',', '\u00a0')
    X = dict(
        lead=('Ақылы медициналық қызметтер, кепілдік берілген көлемнен тыс. Бағалар теңгемен, ҚҚС қоса алғанда.' if kk else
              'Платные медицинские услуги сверх гарантированного объёма. Цены в тенге, с учётом НДС.'),
        bed_h='Стационарда оңалту, 1 төсек-күн' if kk else 'Реабилитация в стационаре, 1 койко-день',
        bed_l='Емдеу, оңалту және тамақ' if kk else 'Восстановительное лечение и реабилитация',
        acc='Күтушінің тұруы' if kk else 'Проживание сопровождающего', acc2='Күтушінің тамағы' if kk else 'Питание сопровождающего',
        per_day='тәулігіне' if kk else 'в сутки',
        search='Іздеу: массаж, укол, тізе, тұз бөлмесі…' if kk else 'Поиск: массаж спины, укол, колено, соляная…',
        all='Барлығы' if kk else 'Все',
        none='Ештеңе табылмады. Басқа сөзді көріңіз немесе қоңырау шалыңыз: 8 (7262) 46-43-66' if kk else 'Ничего не нашлось. Попробуйте другое слово или позвоните: 8 (7262) 46-43-66',
        ask='Бағасын нақтылаңыз' if kk else 'Цену уточняйте',
        approved='Бас дәрігер 2026 жылғы 18 тамызда бекіткен.' if kk else 'Утверждено главным врачом 18 августа 2026 года.',
        scans='Түпнұсқа прейскурант (сканерленген)' if kk else 'Оригинал прейскуранта (сканы)',
        q='Сұрақтар бойынша' if kk else 'Вопросы по услугам и ценам',
        n='услуг' if not kk else 'қызмет',
    )
    beds = ''.join(f'<div class="pr-bed"><span>{esc(b[li])}</span><b>{fmt(b[2])}<small> {tg}</small></b></div>' for b in P.BED_DAY)
    chips = f'<button type="button" class="pr-chip on" data-cat="">{X["all"]}</button>' + ''.join(
        f'<button type="button" class="pr-chip" data-cat="{g[0]}"><span aria-hidden="true">{g[3]}</span> {esc(g[2] if kk else g[1])}</button>' for g in P.GROUPS)
    secs = []
    for key, ru, kz, ico, items in P.GROUPS:
        rows = []
        for num, nr, nk, u, price in items:
            name = nk if kk else nr
            sub = ' pr-sub' if num == '' else ''
            pr = f'<b class="pr-price">{fmt(price)}<small> {tg}</small></b>' if price else f'<span class="pr-price pr-ask">{X["ask"]}</span>'
            rows.append(f'<li class="pr-row{sub}" data-q="{esc((nr + " " + nk).lower())}"><span class="pr-name">{esc(name)}</span><span class="pr-unit">{P.U[u][li]}</span>{pr}</li>')
        secs.append(f'<section class="pr-sec" id="p-{key}" data-cat="{key}"><h2><span class="pr-ico" aria-hidden="true">{ico}</span>{esc(kz if kk else ru)}<span class="pr-count">{len([i for i in items if i[0] != ""])}</span></h2><ul class="pr-list">{"".join(rows)}</ul></section>')
    scans = ''.join(f'<a href="{u}" data-lb><img src="{u}" alt="{X["scans"]} {i + 1}" loading="lazy"></a>' for i, u in enumerate(PRICE_IMG))
    return page_head(lang, t['prices'], X['lead'], crumbs=[(t['patients'], 'hospitalization.html')]) + f'''
<section class="wrap pr-top">
  <div class="pr-hero"><span class="tag">{X['bed_h']}</span><div class="pr-beds">{beds}</div><p class="muted">{X['bed_l']}</p></div>
  <div class="pr-side">
    <div class="pr-mini"><span>{X['acc']}</span><b>525<small> {tg}</small></b><em>{X['per_day']}</em></div>
    <div class="pr-mini"><span>{X['acc2']}</span><b>3&nbsp;722<small> {tg}</small></b><em>{X['per_day']}</em></div>
  </div>
</section>
<section class="wrap pr-tools">
  <label class="pr-search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input type="search" placeholder="{X['search']}" aria-label="{X['search']}" data-pr-q></label>
  <div class="pr-chips" role="group">{chips}</div>
  <p class="pr-found" hidden aria-live="polite" data-l1="{'Табылды:' if kk else 'Найдено:'}" data-l2="{'іздедік' if kk else 'искали'}"></p>
</section>
<div class="wrap pr-body">{"".join(secs)}<p class="pr-none" hidden>{X['none']}</p>
  <div class="pr-foot"><p class="muted">{X['approved']} {X['q']}: <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
  <details class="ab-more" style="margin:16px 0 0;max-width:none"><summary style="text-align:left">{X['scans']}</summary><div class="pr-scans">{scans}</div></details></div>
</div>
<dialog class="lb" aria-label="{X['scans']}"><button class="pm-close" type="button" aria-label="×">×</button><img alt=""></dialog>'''

def dept_page(lang, key, url_part, tag, lead):
    t = T[lang]
    people = staff_from(page(url_part))
    photos = STAFF_IMG.get(key, [])
    cards = []
    for n, pp in enumerate(people):
        role = pp['role']
        if n == 0:   # на старом сайте у двух заведующих перепутаны подписи — даём нейтральную
            role = 'Бөлімше меңгерушісі' if lang == 'kk' else 'Заведующая отделением'
        badge = f'<span class="head-badge">{t["head"]}</span>' if n == 0 else ''
        name = pp['name']
        role_t = cap(sentence(role))
        photo = zimg(photos[n]) if n < len(photos) else None
        av = f'<img src="{photo}" alt="{esc(name)}" loading="lazy">' if photo else esc(initials(name))
        modal = person_modal(lang, name, role_t, photo, pp['bio'], n == 0)
        more = 'Толығырақ' if lang == 'kk' else 'Подробнее'
        cards.append(f'''<article class="person" tabindex="0" role="button" aria-haspopup="dialog" data-person>{badge}
  <div class="person-top"><div class="avatar">{av}</div>
  <div><h3>{esc(name)}</h3><p class="role">{esc(role_t)}</p></div></div>
  <span class="person-more">{more} <span aria-hidden="true">›</span></span>
  <template>{modal}</template></article>''')
    body = page_head(lang, t[key], lead, crumbs=[(t['depts'], 'index.html#departments')]) + f'''
<section class="wrap"><h2 class="h2" style="padding-top:56px">{t['staff']}</h2>
<div class="staff">{''.join(cards)}</div></section>
<dialog class="pmodal" aria-label="{t['bio']}"><button class="pm-close" type="button" aria-label="{'Жабу' if lang == 'kk' else 'Закрыть'}">×</button><div class="pm-body"></div></dialog>'''
    return body

def doc_list(items, t):
    li = []
    for title, href in items:
        if href:
            li.append(f'<li><a href="{esc(href)}" target="_blank" rel="noopener"><span class="ico" aria-hidden="true">PDF</span><span class="t">{esc(title)}</span><span class="go">{t["open_pdf"]} ›</span></a></li>')
        else:
            li.append(f'<li><span class="nofile"><span class="ico" aria-hidden="true">—</span><span class="t">{esc(title)}</span><span>{t["nofile"]}</span></span></li>')
    return '<ul class="doc-list">' + ''.join(li) + '</ul>'

def titles_after_header(p):
    ls = lines_of(p)
    return ls[1:]

# ---------------------------------------------------------------- build
INDEX = {'kk': [], 'ru': []}
def idx_add(lang, url, title, body):
    txt = re.sub(r'<(script|template|style)[^>]*>.*?</\1>', ' ', body, flags=re.S)
    txt = html.unescape(re.sub(r'<[^>]+>', ' ', txt))
    txt = re.sub(r'\s+', ' ', txt).strip()
    INDEX[lang].append({'t': title, 'u': url, 'x': txt[:2000]})

def build(lang):
    t = T[lang]
    base = OUT if lang == 'kk' else os.path.join(OUT, 'ru')
    os.makedirs(os.path.join(base, 'news'), exist_ok=True)
    news = news_items(lang)
    files = {}

    # home
    nc = ''.join(f'''<a class="news-card" href="news/{i + 1}.html">{cover(i)}<span class="date">{DATES.get(i, '')}</span><h3>{esc(n['title'])}</h3><p>{esc(excerpt(n['lines'], 110))}</p></a>''' for i, n in enumerate(news[:3]))
    home = f'''
<section class="hero"><div class="wrap center">
  <p class="eyebrow">{t['name']}</p>
  <h1 class="h-hero" style="margin-top:16px">{t['hero_h']}</h1>
  <p class="lead">{t['hero_l']}</p>
  <div class="btns"><a class="btn" href="hospitalization.html">{t['how']}</a><a class="btn ghost" href="#departments">{t['about_depts']} ›</a></div>
  <div class="hero-pic"><img src="{zimg(HERO_IMG)}" alt="{t['hero_pic']}"></div>
</div></section>
<section class="section" style="padding:80px 0"><div class="wrap stats">
  <div class="stat"><b data-count="3183">3 183</b><span>{t['st1']}</span></div>
  <div class="stat"><b data-count="150">150</b><span>{t['st2']}</span></div>
  <div class="stat"><b data-count="4">4</b><span>{t['st3']}</span></div>
  <div class="stat"><b data-count="1996" data-from="1900" data-plain="1">1996</b><span>{t['st4']}</span></div>
</div></section>
<section class="section soft" id="departments"><div class="wrap">
  <h2 class="h2 center">{t['d_h']}</h2><p class="lead center" style="margin-top:12px">{t['d_l']}</p>
  <div class="grid" style="margin-top:56px">
    <a class="card" href="adult.html"><span class="tag">100 {t['beds']}</span><h3>{t['adult']}</h3><p>{t['d1']}</p><span class="more">{t['staff']} ›</span></a>
    <a class="card" href="children.html"><span class="tag">50 {t['beds']}</span><h3>{t['child']}</h3><p>{t['d2']}</p><span class="more">{t['staff']} ›</span></a>
    <a class="card" href="medrehab.html"><span class="tag">{t['physio']}</span><h3>{t['med']}</h3><p>{t['d3']}</p><span class="more">{t['staff']} ›</span></a>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <h2 class="h2">{t['prof']}</h2>
  <div class="tiles" style="margin-top:40px">
    <div class="tile">{ICON['brain']}<h3>{t['p1']}</h3><p>{t['both']}</p></div>
    <div class="tile">{ICON['bone']}<h3>{t['p2']}</h3><p>{t['both']}</p></div>
    <div class="tile">{ICON['heart']}<h3>{t['p3']}</h3><p>{t['both']}</p></div>
    <div class="tile">{ICON['lung']}<h3>{t['p4']}</h3><p>{t['adults_app']}</p></div>
  </div>
</div></section>
<section class="section dark"><div class="wrap">
  <h2 class="h2">{t['how']}</h2><p class="lead" style="margin-top:12px">{t['how_l']}</p>
  <div class="steps">
    <div class="step"><span class="n">{'1' + t['step'] if lang == 'kk' else t['step'] + '1'}</span><h3>{t['s1h']}</h3><p>{t['s1']}</p></div>
    <div class="step"><span class="n">{'2' + t['step'] if lang == 'kk' else t['step'] + '2'}</span><h3>{t['s2h']}</h3><p>{t['s2']}</p></div>
    <div class="step"><span class="n">{'3' + t['step'] if lang == 'kk' else t['step'] + '3'}</span><h3>{t['s3h']}</h3><p>{t['s3']}</p></div>
  </div>
  <div class="links-row"><a href="hospitalization.html">{t['full_list']} ›</a><a href="hospitalization.html#contra">{t['contra']} ›</a><a href="prices.html">{t['prices']} ›</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="row-head"><h2 class="h2">{t['news']}</h2><a href="news.html">{t['all_news']} ›</a></div>
  <div class="news-grid">{nc}</div>
</div></section>'''
    files['index'] = (t['name'], home)

    # about
    ap = page('ru/О-ЦЕНТРЕ' if lang == 'ru' else '/ОРТАЛЫҚ-ТУРАЛЫ')
    L = lines_of(ap)
    i_hist = 2
    i_ind = next(i for i, l in enumerate(L) if l == 'Показатели')
    i_after = next(i for i, l in enumerate(L) if l.startswith('С января') or l.startswith('2020 жылдың'))
    i_mis = L.index('Миссия')
    i_vis = L.index('Видение' if lang == 'ru' else 'Болжам')
    i_goal = L.index('Цели и задачи' if lang == 'ru' else 'Мақсаты мен міндеттері')
    hist = L[i_hist:i_ind] + L[i_after:i_mis]
    rows_ru = [('Число коек', '270', '240', '240 (с октября — 150)'), ('Пролечено больных в стационаре', '2 559', '2 442', '2 249'),
               ('Проведено койко-дней', '43 543', '42 926', '40 641'), ('Средняя занятость койки в году', '161,3', '178,8', '169,3'),
               ('Средний срок пребывания, дней', '17,0', '17,5', '18,1'), ('Оборот койки', '9,5', '10,1', '9,4'),
               ('Пролечено амбулаторно (АПП)', '890', '848', '934'), ('Всего пролечено по центру', '3 449', '3 290', '3 183')]
    kk_names = ['Төсек саны', 'Стационарда емделгендер', 'Төсек-күн саны', 'Төсектің жылдық орташа жұмысы', 'Емделудің орташа ұзақтығы, күн',
                'Төсек айналымы', 'Амбулаториялық емделгендер (АЕК)', 'Орталық бойынша барлығы емделгендер']
    rows = [(kk_names[i] if lang == 'kk' else r[0],) + r[1:] for i, r in enumerate(rows_ru)]
    if lang == 'kk': rows[0] = (rows[0][0], '270', '240', '240 (қазаннан бастап — 150)')
    tbl = '<div class="table-box"><table><thead><tr><th></th><th class="num">2023</th><th class="num">2024</th><th class="num">2025</th></tr></thead><tbody>' + \
          ''.join(f'<tr><td>{esc(r[0])}</td><td class="num">{r[1]}</td><td class="num">{r[2]}</td><td class="num">{r[3]}</td></tr>' for r in rows) + '</tbody></table></div>'
    kk = lang == 'kk'
    A = dict(
        kicker='Біз туралы' if kk else 'О нас',
        h='Қозғалысты, күшті және<br>сенімді қайтарамыз' if kk else 'Возвращаем движение,<br>силы и уверенность',
        lead=('1996 жылдан бері Жамбыл облысының ересектері мен балаларына медициналық оңалту көмегін көрсетеміз.' if kk else
              'С 1996 года помогаем взрослым и детям Жамбылской области восстановиться после болезней и травм.'),
        s1='жыл тәжірибе' if kk else 'лет опыта', s2='төсек' if kk else 'коек', s3='2025 жылы емделді' if kk else 'пролечено в 2025 году', s4='оңалту бейіні' if kk else 'профиля реабилитации',
        values='Біз неге сенеміз' if kk else 'Во что мы верим',
        tl='Тарих' if kk else 'Путь центра',
        tl_l='Ана мен бала орталығынан облыстық оңалту орталығына дейін.' if kk else 'От центра «Материнство и детство» к областному реабилитационному центру.',
        gal='Орталық суреттерде' if kk else 'Центр в фотографиях',
        ind_l='Соңғы үш жылдағы негізгі көрсеткіштер.' if kk else 'Ключевые цифры за последние три года.',
        total='Барлығы емделгендер' if kk else 'Всего пролечено',
        full='Толық тарихы' if kk else 'Подробная история',
        cta_h='Емделуге жазылғыңыз келе ме?' if kk else 'Хотите пройти реабилитацию?',
        cta_l='Емдеуге жатқызу тәртібі мен қажетті құжаттар тізімімен танысыңыз.' if kk else 'Узнайте порядок госпитализации и список документов.',
        cta_b='Қалай түсуге болады' if kk else 'Как попасть на лечение',
    )
    TL = [
        ('1996', '10 сәуір' if kk else '10 апреля', '«Ана мен баланы аялау» орталығы ашылды' if kk else 'Открыт центр «Материнство и детство»',
         ('С.А. Назарбаеваның қатысуымен ашылды. Жүкті әйелдерге, балаларға және аналарға, әсіресе шалғай ауылдардан, аз қамтылған және көп балалы отбасылардан көмек көрсетті.' if kk else
          'Открыт при участии С.А. Назарбаевой. Помогал беременным женщинам, детям и мамам, прежде всего из отдалённых сёл, малообеспеченных и многодетных семей.')),
        ('2020', 'қаңтар' if kk else 'январь', 'Оңалтуға бағыт' if kk else 'Поворот к реабилитации',
         ('Орталық ересектер мен балаларды сауықтыру, қалпына келтіру және мүгедектіктің алдын алу бойынша жұмысты бастады.' if kk else
          'Центр начал восстанавливать утраченные функции у взрослых и детей, снижать риск инвалидности и закреплять результат предыдущего этапа лечения.')),
        ('2021', 'сәуір' if kk else 'апрель', '«Жамбыл облыстық оңалту орталығы»' if kk else '«Жамбылский областной реабилитационный центр»',
         ('Облыс әкімдігінің №72 қаулысымен қайта аталды. Негізгі бейін — халыққа медициналық оңалту қызметтері.' if kk else
          'Переименован постановлением акимата области №72. Основной профиль — медицинская реабилитация для населения.')),
        ('2025', 'бүгін' if kk else 'сегодня', 'Үш бөлімше, 3 183 пациент' if kk else 'Три отделения, 3 183 пациента',
         ('Ересектер мен балаларды оңалту бөлімшелері және медициналық оңалту бөлімшесі. 2025 жылы орталықта 3 183 адам емделді.' if kk else
          'Отделения взрослой и детской реабилитации и отделение медицинской реабилитации. За 2025 год у нас пролечились 3 183 человека.')),
    ]
    MI = {
        'mission': '<path d="M12 21s-7-4.5-7-11a4 4 0 017-2.6A4 4 0 0119 10c0 6.5-7 11-7 11z"/>',
        'vision': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
        'goals': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    }
    mvv_txt = {'mission': ' '.join(L[i_mis + 1:i_vis]).replace('с целью снижение', 'с целью снижения'), 'vision': ' '.join(L[i_vis + 1:i_goal]).replace('Казахстанепо', 'Казахстане по'), 'goals': ' '.join(L[i_goal + 1:])}
    mvv = ''.join(f'<article class="ab-val rv"><span class="ab-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{MI[k]}</svg></span><h3>{t[k]}</h3><p>{esc(mvv_txt[k])}</p></article>' for k in ('mission', 'vision', 'goals'))
    tl = ''.join(f'<li class="rv"><div class="tl-year">{y}<small>{d}</small></div><div class="tl-dot" aria-hidden="true"></div><div class="tl-card"><h3>{esc(h)}</h3><p>{esc(x)}</p></div></li>' for y, d, h, x in TL)
    gal = ''.join(f'<a class="ab-g{i}" href="{zimg(x)}" data-lb><img src="{zimg(x)}" alt="{t["about"]}" loading="lazy"></a>' for i, x in enumerate(ABOUT_IMG))
    totals = [(2023, 3449), (2024, 3290), (2025, 3183)]
    bars = ''.join(f'<div class="ab-bar"><span class="ab-bar-v"><b data-count="{v}">{v:,}</b></span><span class="ab-bar-f" style="--h:{v / 3449 * 100:.1f}%"></span><span class="ab-bar-y">{y}</span></div>'.replace(',', ' ') for y, v in totals)
    about = f'''<section class="ab-hero"><div class="wrap">
  <nav class="crumbs" aria-label="breadcrumbs"><a href="index.html">{t['home']}</a></nav>
  <p class="eyebrow">{A['kicker']}</p>
  <h1 class="h-hero">{A['h']}</h1>
  <p class="lead">{A['lead']}</p>
</div>
<div class="wrap"><div class="ab-cover"><img src="{zimg(HERO_IMG)}" alt="{t['hero_pic']}"></div></div></section>
<section class="section" style="padding:72px 0"><div class="wrap stats">
  <div class="stat"><b data-count="30">30</b><span>{A['s1']}</span></div>
  <div class="stat"><b data-count="150">150</b><span>{A['s2']}</span></div>
  <div class="stat"><b data-count="3183">3 183</b><span>{A['s3']}</span></div>
  <div class="stat"><b data-count="4">4</b><span>{A['s4']}</span></div>
</div></section>
<section class="section soft"><div class="wrap">
  <h2 class="h2 center">{A['values']}</h2>
  <div class="ab-vals">{mvv}</div>
</div></section>
<section class="section"><div class="wrap">
  <h2 class="h2 center">{A['tl']}</h2><p class="lead center" style="margin-top:12px">{A['tl_l']}</p>
  <ol class="tl">{tl}</ol>
  <details class="ab-more"><summary>{A['full']}</summary><div class="prose">{prose(hist)}</div></details>
</div></section>
<section class="section soft"><div class="wrap">
  <h2 class="h2 center">{A['gal']}</h2>
  <div class="ab-gal">{gal}</div>
</div></section>
<section class="section"><div class="wrap">
  <h2 class="h2 center">{t['indicators']}</h2><p class="lead center" style="margin-top:12px">{A['ind_l']}</p>
  <div class="ab-ind">
    <div class="ab-chart rv"><h3>{A['total']}</h3><div class="ab-bars">{bars}</div></div>
    <div class="rv">{tbl}</div>
  </div>
</div></section>
<section class="section soft"><div class="wrap ab-cta">
  <h2 class="h2">{A['cta_h']}</h2><p class="lead">{A['cta_l']}</p>
  <div class="btns" style="justify-content:center"><a class="btn" href="hospitalization.html">{A['cta_b']}</a><a class="btn ghost" href="contacts.html">{t['contacts']} ›</a></div>
</div></section>
<dialog class="lb" aria-label="{A['gal']}"><button class="pm-close" type="button" aria-label="×">×</button><img alt=""></dialog>'''
    files['about'] = (t['about'], about)

    # departments
    if lang == 'ru':
        files['adult'] = (t['adult'], dept_page(lang, 'adult', 'ru/Отделение-взрослой-реабилитации', '100', t['d1']))
        files['children'] = (t['child'], dept_page(lang, 'child', 'ru/Отделение-Детской-Реабилитации', '50', t['d2']))
        files['medrehab'] = (t['med'], dept_page(lang, 'med', 'ru/Отделение-медицинской-реабилитации', '', t['d3']))
    else:
        files['adult'] = (t['adult'], dept_page(lang, 'adult', '/Ересектерді-оңалту-бөлімшесі', '100', t['d1']))
        files['children'] = (t['child'], dept_page(lang, 'child', '/Балаларды-оңалту-бөлімшесі', '50', t['d2']))
        files['medrehab'] = (t['med'], dept_page(lang, 'med', '/Медициналық-оңалту-бөлімшесі', '', t['d3']))

    # prose pages
    def prose_page(key, url_part, lead='', crumbs=None, pre=''):
        L = titles_after_header(page(url_part))
        if L and norm(L[0]).lower() == t[key].lower(): L = L[1:]
        return page_head(lang, t[key], lead, crumbs=crumbs) + f'<div class="wrap"><div class="prose">{pre}{prose(L)}</div></div>'

    hp = titles_after_header(page('ru/Перечень-документов-необходимых-для-госпитализации' if lang == 'ru' else '/Емдеуге-жатқызу-үшін-қажетті-құжаттар'))
    contra_title = 'Противопоказания для второго и третьего этапа реабилитации' if lang == 'ru' else 'Оңалтудың екінші және үшінші кезеңдеріне қарсы көрсетілімдер'
    MARK = re.compile(r'(перечень документов необходимых для госпитализации|құжаттардың тізбесі|жатқызу үшін қажетті құжаттар)', re.I)
    parts, cur = [], []
    for l in hp:
        if MARK.search(l):
            parts.append(cur); cur = [l]
        else:
            cur.append(l)
    parts.append(cur)
    contra_lines = [l for l in parts[0] if not re.search(r'противопоказания для|қарсы көрсетілімдер', l, re.I)]
    sec_html = ''
    for part in parts[1:]:
        head, rest = part[0], part[1:]
        if len(head) < 75 and rest:          # стандартная строка «Перечень…» — заголовок в следующей строке
            head, rest = rest[0], rest[1:]
        head = cap(sentence(head).rstrip(':'))
        sub = ''
        if rest and len(rest[0]) < 60 and not rest[0].endswith('.'):
            sub = f'<p class="muted">{esc(cap(sentence(rest[0])))}</p>'; rest = rest[1:]
        sec_html += f'<h2>{esc(head)}</h2>{sub}<ul>' + ''.join(f'<li>{linkify(l)}</li>' for l in rest) + '</ul>'
    contra = '<ul>' + ''.join(f'<li>{linkify(l)}</li>' for l in contra_lines) + '</ul>'
    hosp_body = page_head(lang, t['hosp'], t['hosp_l'], crumbs=[(t['patients'], 'hospitalization.html')]) + \
        f'<div class="wrap"><div class="prose">{sec_html}<h2 id="contra">{contra_title}</h2>{contra}</div></div>'
    files['hospitalization'] = (t['hosp'], hosp_body)
    files['rules'] = (t['rules'], prose_page('rules', 'ru/Правила-оказания-медицинской-реабилитации' if lang == 'ru' else '/Медициналық-оңалтуды-көрсету-қағидалары', crumbs=[(t['patients'], 'hospitalization.html')]))
    op = titles_after_header(page('ru/ОСМС' if lang == 'ru' else '/МӘМС'))
    files['osms'] = (t['osms_full'], page_head(lang, t['osms_full'], crumbs=[(t['patients'], 'hospitalization.html')]) + f'<div class="wrap"><div class="prose">{prose(op[1:] if is_heading(op[0]) else op)}</div></div>')

    # prices
    files['prices'] = (t['prices'], prices_page(lang, t))

    # documents
    cl = titles_after_header(page('ru/КОРПОРАТИВНЫЕ-ДОКУМЕНТЫ' if lang == 'ru' else '/КОРПОРАТИВТІК-ҚҰЖАТТАР'))
    files['documents'] = (t['corp'], page_head(lang, t['corp'], crumbs=[(t['docs'], 'documents.html')]) +
        f'<div class="wrap" style="padding:56px 24px 96px">{doc_list([(sentence(x), gq(f) if f else None) for x, f in zip(cl, CORP_PDF)], t)}</div>')
    al = titles_after_header(page('ru/Атикоррупция' if lang == 'ru' else '/Сыбайлас-жемқорлыққа-қарсы-іс-қимыл'))
    files['anticorruption'] = (t['anti'], page_head(lang, t['anti'], crumbs=[(t['docs'], 'documents.html')]) +
        f'<div class="wrap" style="padding:56px 24px 96px">{doc_list([(sentence(x), gq(f)) for x, f in zip(al, ANTI_PDF)], t)}</div>')
    pl = titles_after_header(page('ru/Закупки' if lang == 'ru' else '/Закупки'))
    files['procurement'] = (t['proc'], page_head(lang, t['proc'], f"{t['proc_l']}: {PROC_PHONE}", crumbs=[(t['docs'], 'documents.html')]) +
        f'<div class="wrap" style="padding:56px 24px 0"><h2 class="h2" style="font-size:30px;margin-bottom:20px">{t["proc_docs"]}</h2>{doc_list([(x, gq(f)) for x, f in PROC_PDF], t)}</div>'
        f'<div class="wrap"><div class="prose"><h2>{t["proc_info"]}</h2>{prose(pl)}</div></div>')

    # media
    SOC_ICON = {
        'Instagram': ('#E1306C', '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#fff" stroke="none"/></svg>'),
        'Facebook': ('#1877F2', '<svg viewBox="0 0 24 24" fill="#fff"><path d="M14 8h3V4h-3c-2.8 0-4 1.7-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z"/></svg>'),
        'YouTube': ('#FF0000', '<svg viewBox="0 0 24 24" fill="#fff"><path d="M9.5 8v8l7-4z"/></svg>'),
    }
    soc_sub = {'kk': {'Instagram': 'Фото және жаңалықтар', 'Facebook': 'Жаңалықтар мен хабарландырулар', 'YouTube': 'Біздің бейнеарна'},
               'ru': {'Instagram': 'Фото и новости', 'Facebook': 'Новости и объявления', 'YouTube': 'Наш видеоканал'}}[lang]
    go = 'Өту' if lang == 'kk' else 'Перейти'
    soc = ''.join(f'<a class="card soft-card soc-card" href="{u}" target="_blank" rel="noopener"><span class="soc-ico" style="background:{SOC_ICON[n][0]}" aria-hidden="true">{SOC_ICON[n][1]}</span><h3>{n}</h3><p>{soc_sub[n]}</p><span class="btn small">{go} ↗</span></a>' for n, u in SOCIAL)
    kk = lang == 'kk'
    MP4 = [('gallery/ADILETGov.mp4', '', 'ADILETGov', 'ADILETGov'), ('gallery/ADILETGov қаз.mp4', '', 'ADILETGov (қазақша)', 'ADILETGov (на казахском)'),
           ('gallery/Қызылша (корь).mp4', 'gallery/get.jpg', 'Қызылша', 'Корь'), ('gallery/Диспорт.mp4', 'gallery/get (1).jpg', 'Диспорт', 'Диспорт'),
           ('gallery/Эрготерапияның мақсаты.mp4', 'gallery/get (4).jpg', 'Эрготерапияның мақсаты', 'Цель эрготерапии'),
           ('gallery/Эрготерапи́я.mp4', 'gallery/get (3).jpg', 'Эрготерапия', 'Эрготерапия'),
           ('gallery/Комплекс Б.mp4', 'gallery/snapinsta.jpg', 'Б кешені', 'Комплекс Б'),
           ('gallery/Емдік дене шынықтыру (ЕДШ),.mp4', 'gallery/get (5).jpg', 'Емдік дене шынықтыру (ЕДШ)', 'Лечебная физкультура (ЛФК)'),
           ('gallery/WhatsApp Video 2023-09-29 at 11.11.53-ts1695965996.mp4', '', 'Орталық өмірінен, 29.09.2023', 'Из жизни центра, 29.09.2023'),
           ('gallery/WhatsApp Video 2023-10-11 at 11.58.18-ts1698654787.mp4', '', 'Орталық өмірінен, 11.10.2023', 'Из жизни центра, 11.10.2023'),
           ('gallery/video_2024-06-13_16-48-06.mp4', '', 'Орталық өмірінен, 13.06.2024', 'Из жизни центра, 13.06.2024'),
           ('gallery/video_2024-06-13_16-54-08.mp4', '', 'Орталық өмірінен, 13.06.2024 (2)', 'Из жизни центра, 13.06.2024 (2)')]
    YT = [('jwl9bkH9EeM', '2026 жылдан бастап МӘМС бірнеше созылмалы ауруды қамтиды') if kk else ('L8HTxFVNWWM', 'С 2026 года ОСМС покрывает больше хронических заболеваний'),
          ('Io9VcMDE3Ik', 'Қыстағы оңалту орталығы' if kk else 'Реабилитационный центр зимой'),
          ('fqIslbCayKk', 'Интернеттегі қауіпсіздік') if kk else ('__MyemUOP-A', 'Безопасность в интернете'),
          ('AKrUCbXdlFo', 'Қызметкерлер жұмыс күнін таңғы жаттығудан бастайды' if kk else 'Сотрудники начинают день с утренней зарядки'),
          ('1J1lD5nobmU', 'Dari KZ') if kk else ('vI6H7HcXOyY', 'Dari KZ'),
          ('qI-EZIcYuuo', 'DariKz нұсқаулығы') if kk else ('tCCDywrPl0k', 'Инструкция DariKz')]
    IG = 'C39YiVctoIh C3-QwLwM3Oy C4xm3_vM5vn C5ndge2MBYT C6Imi5-sAZ4 C6ikh_vsRui C7BtviHMWu0 C4qBebrsnSw C3mnd71smXW C4c4e3rsQAE C4su7wwsx-0 C5VeVzdsw_U C6WL2TzM7Ul C679waqsyWP C7Q5n7qsmMY C57wMg-s7ap'.split()
    M = dict(yt='YouTube-арнадан' if kk else 'С нашего YouTube-канала', own='Орталық бейнелері' if kk else 'Видео центра',
             ig='Instagram-дағы жазбалар' if kk else 'Публикации в Instagram', more='Тағы көрсету' if kk else 'Показать ещё',
             all_yt='Барлық бейнелер YouTube-та ↗' if kk else 'Все видео на YouTube ↗', play='Ойнату' if kk else 'Смотреть')
    yt_url = dict(SOCIAL)['YouTube']
    ig_url = dict(SOCIAL)['Instagram']
    yt = ''.join(f'<figure class="md-card"><button type="button" class="yt-lite" data-yt="{vid}" aria-label="{M["play"]}: {esc(title)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy"><span class="yt-play" aria-hidden="true"></span></button><figcaption>{esc(title)}</figcaption></figure>' for vid, title in YT)
    own = ''.join(f'<figure class="md-card"><video controls preload="metadata" playsinline{(f" poster=" + chr(34) + zimg(po) + chr(34)) if po else ""}><source src="{zimg(src)}#t=0.5" type="video/mp4"></video><figcaption>{esc(tk if kk else tr)}</figcaption></figure>' for src, po, tk, tr in MP4)
    ig = ''.join(f'<div class="ig-card{" ig-more" if i >= 6 else ""}"><iframe src="https://www.instagram.com/p/{c}/embed" loading="lazy" title="Instagram {i + 1}" allowtransparency="true"></iframe></div>' for i, c in enumerate(IG))
    files['media'] = (t['media'], page_head(lang, t['media_h'], t['media_l']) +
        f'<div class="wrap" style="padding:56px 24px 0"><div class="grid">{soc}</div></div>'
        f'<section class="wrap md-sec"><div class="map-head"><h2 class="h2" style="font-size:30px">{M["yt"]}</h2><a class="btn ghost" href="{yt_url}" target="_blank" rel="noopener">{M["all_yt"]}</a></div><div class="md-grid">{yt}</div></section>'
        f'<section class="wrap md-sec"><h2 class="h2" style="font-size:30px;margin-bottom:20px">{M["own"]}</h2><div class="md-grid">{own}</div></section>'        f'<div style="height:96px"></div>')

    # news
    cards = ''.join(f'''<a class="news-card" href="news/{i + 1}.html">{cover(i)}<span class="date">{DATES.get(i, '')}</span><h3>{esc(n['title'])}</h3><p>{esc(excerpt(n['lines']))}</p></a>''' for i, n in enumerate(news))
    nq = 'Жаңалықтардан іздеу…' if lang == 'kk' else 'Поиск по новостям…'
    files['news'] = (t['news'], page_head(lang, t['news'], t['news_l']) + f'<div class="wrap" style="padding:40px 24px 96px"><label class="pr-search" style="max-width:520px;margin-bottom:28px"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input type="search" placeholder="{nq}" aria-label="{nq}" data-nq></label><div class="news-grid">{cards}</div><p class="pr-none" data-nnone hidden>{"Ештеңе табылмады" if lang == "kk" else "Ничего не найдено"}</p></div>')
    for i, n in enumerate(news):
        body = page_head(lang, n['title'], DATES.get(i, ''), depth=1, crumbs=[(t['news'], '../news.html')]) + \
            f'<div class="wrap"><div class="prose">{news_gallery(i)}{prose(n["lines"])}<p style="margin-top:40px"><a href="../news.html">‹ {t["back"]}</a></p></div></div>'
        idx_add(lang, f'news/{i + 1}.html', n['title'], body)
        with open(os.path.join(base, 'news', f'{i + 1}.html'), 'w', encoding='utf-8') as f:
            f.write(layout(lang, f'news/{i + 1}', n['title'], body, depth=1, alt_slug=f'news/{i + 1}'))

    # contacts
    q = urllib.parse.quote('Тараз, улица Ултанбаева, 111')
    contacts = page_head(lang, t['contacts'], t['contacts_l']) + f'''
<div class="wrap contact-grid">
  <div class="card soft-card"><span class="tag">{t['addr_h']}</span><h3>{t['address']}</h3><p>{t['city']}</p><p><b style="color:var(--ink)">{t['branch']}:</b> {t['branch_addr']}</p></div>
  <div class="card soft-card"><span class="tag">{t['phones']}</span><h3><a href="tel:{PHONE_TEL}" style="color:var(--ink)">{PHONE}</a></h3><p>{t['phone_l']}</p><p>{t['fax_l']}: {FAX}<br>{t['proc_l']}: {PROC_PHONE}</p></div>
  <div class="card soft-card"><span class="tag">{t['hours_h']}</span><h3>{t['hours']}</h3><p>{t['lunch']}<br>{t['wknd']}</p></div>
  <div class="card soft-card"><span class="tag">{t['write']}</span><h3><a href="mailto:{MAIL}" style="color:var(--ink)">{MAIL}</a></h3><p>{t['social']}: {', '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOCIAL)}</p></div>
</div>'''
    kk = lang == 'kk'
    F = dict(h='Бізге жазыңыз' if kk else 'Напишите нам', l=('Сұрағыңызды қалдырыңыз — хат пошта бағдарламаңызда ашылады, оны тек жіберу қалады.' if kk else 'Оставьте вопрос: письмо откроется в вашей почтовой программе, останется только отправить.'),
             name='Аты-жөніңіз' if kk else 'Ваше имя', phone='Телефон', topic='Тақырып' if kk else 'Тема',
             topics=(['Емдеуге жатқызу', 'Ақылы қызметтер мен бағалар', 'Құжаттар', 'Ұсыныс немесе шағым', 'Басқа'] if kk else ['Госпитализация', 'Платные услуги и цены', 'Документы', 'Предложение или жалоба', 'Другое']),
             msg='Хабарлама' if kk else 'Сообщение', send='Хат жазу' if kk else 'Написать письмо',
             note=('Жедел сұрақтар бойынша қоңырау шалыңыз: ' if kk else 'По срочным вопросам звоните: '))
    opts = ''.join(f'<option>{x}</option>' for x in F['topics'])
    contacts += f'''<section class="wrap cform-sec"><div class="cform-box">
  <div><h2 class="h2" style="font-size:32px">{F['h']}</h2><p class="muted" style="margin-top:10px">{F['l']}</p><p class="muted" style="margin-top:14px">{F['note']}<a href="tel:{PHONE_TEL}">{PHONE}</a></p></div>
  <form class="cform" data-mail="{MAIL}" novalidate>
    <label>{F['name']}<input name="name" required autocomplete="name"></label>
    <label>{F['phone']}<input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+7 ___ ___ __ __"></label>
    <label class="full">{F['topic']}<select name="topic">{opts}</select></label>
    <label class="full">{F['msg']}<textarea name="msg" rows="5" required></textarea></label>
    <button class="btn full" type="submit">{F['send']} ›</button>
  </form></div></section>'''
    files['contacts'] = (t['contacts'], contacts)

    for slug, (title, body) in files.items():
        idx_add(lang, slug + '.html', title, body)
        with open(os.path.join(base, slug + '.html'), 'w', encoding='utf-8') as f:
            f.write(layout(lang, slug, title, body))
    return len(files) + len(news)

if __name__ == '__main__':
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(HERE, 'assets'), os.path.join(OUT, 'assets'))
    n = build('kk') + build('ru')
    for lg in ('kk', 'ru'):
        with open(os.path.join(OUT, 'assets', f'search-{lg}.json'), 'w', encoding='utf-8') as f:
            json.dump(INDEX[lg], f, ensure_ascii=False, separators=(',', ':'))
    urls = [SITE + ('' if lg == 'kk' else 'ru/') + (it['u'] if it['u'] != 'index.html' else '') for lg in ('kk', 'ru') for it in INDEX[lg]]
    with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{urllib.parse.quote(u, safe=":/")}</loc></url>\n' for u in urls) + '</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\nSitemap: ' + SITE + 'sitemap.xml\n')
    t = T['kk']; tr = T['ru']
    nf = f'''<section class="nf"><div class="wrap"><p class="nf-code">404</p>
<h1 class="h-page">Бет табылмады</h1><p class="lead">Мұндай бет жоқ немесе ол көшірілген.</p>
<h2 class="h2" style="font-size:28px;margin-top:28px">Страница не найдена</h2><p class="lead">Такой страницы нет или она была перемещена.</p>
<div class="btns" style="margin-top:28px"><a class="btn" href="index.html">Басты бет</a><a class="btn ghost" href="ru/index.html">Главная страница ›</a><button type="button" class="btn ghost" data-search>Іздеу / Поиск</button></div></div></section>'''
    page = layout('kk', '404', 'Бет табылмады / Страница не найдена', nf)
    base = '/' + SITE.split('/', 3)[3]
    page = page.replace('<head>', f'<head>\n<base href="{base}">', 1).replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
    with open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    print('pages:', n)
