"""Cat First privacy policy texts: the source for the site's /ru|en/privacy/ pages (tools/build.py builds them).
Copied word for word on 08.12.2026 from Desktop/Cat First/scripts/make_policy.py, the text agreed with the owner;
facts: PRIVACY_RULES.md in the Android repo. From now on this file is the source: change the texts here only.
Each section: (heading, [items]); an item is a paragraph string or a list (bullets). **x** = bold."""

DATE = {'ru': '8 декабря 2026 г.', 'en': 'December 8, 2026'}
MAIL = 'catfirstsupport@gmail.com'
NAME = 'Vladislav Kazachek'

# ---------------------------------------------------------------- texts
# Each section: (heading, [items]); an item is a paragraph string or a list (bullets). **x** = bold.

def android_ru():
    return {
        'title': 'Политика конфиденциальности Cat First для Android',
        'short': [
            'Разработчик не получает ваши данные: у приложения нет сервера, аккаунтов, аналитики и рекламы, и даже нет доступа в интернет.',
            'Всё, что вы вводите о своих кошках, хранится на вашем телефоне и в файлах резервных копий, которые вы сохраняете сами.',
            'Если на телефоне включено резервное копирование Google, Android может сохранить данные приложения в вашей зашифрованной копии Google. Разработчик к ней доступа не имеет.',
        ],
        'sections': [
            ('Кто разработчик', [
                'Cat First — приложение для владельцев кошек. Его разработал и поддерживает частное лицо, %s. По любым вопросам о данных пишите на %s.' % (NAME, MAIL),
            ]),
            ('Какие данные есть в приложении', [
                'Только те, что вы вводите сами:',
                ['профили кошек и их фото;', 'лекарства, курсы, прививки и визиты к ветеринару;', 'вес, настроение и заметки к ним, дневник симптомов;', 'напоминания и настройки приложения.'],
                'Регистрация и аккаунт не нужны. Имя, телефон, адрес почты или другие данные о вас приложение не запрашивает.',
            ]),
            ('Где хранятся данные', [
                'Внутри приложения на вашем телефоне. В Android-приложении нет разрешения на доступ в интернет, поэтому оно не может отправить данные ни разработчику, ни кому-либо ещё.',
            ]),
            ('Что получает разработчик', [
                '**Ничего.** Разработчик не собирает, не получает, не хранит, не обрабатывает и не продаёт ваши данные и не передаёт их третьим лицам. В приложении нет аналитики, рекламы, отчётов о сбоях и других сторонних сервисов, которые собирали бы данные.',
                'Единственное исключение — письма, которые вы сами отправите в поддержку (см. ниже).',
            ]),
            ('Резервные копии', [
                '**Файл резервной копии.** В Настройках вы можете сохранить файл копии или включить ежедневную автокопию. Место для файла выбираете вы: память телефона, карта памяти или облачная папка, например Google Диск. Файл хранится там по правилам этого места. Приложение никуда его не отправляет.',
                '**Резервная копия Google.** Если на телефоне включено «Резервное копирование Google», Android сам сохраняет данные приложения (кошки, записи, фото, настройки) в вашу зашифрованную резервную копию в аккаунте Google по правилам Google и возвращает их при переустановке или на новом телефоне. Это делает система, а не приложение. Разработчик к копии доступа не имеет. В неё не попадают: доступ к папке автокопии, служебные отметки напоминаний и локальные копии базы на телефоне. Отключить копию можно в настройках телефона: «Google» → «Резервное копирование».',
            ]),
            ('Разрешения', [
                ['**Уведомления** — для напоминаний о лекарствах, прививках и визитах. Запрашиваются, когда вы включаете первое напоминание.',
                 '**Запуск после перезагрузки** — чтобы снова поставить напоминания после перезагрузки телефона.',
                 '**Геопозиция** (приблизительная и точная) — только когда вы нажимаете «Найти клиники поблизости». Координаты передаются приложению карт на телефоне (например, Google Картам), чтобы найти ветеринарные клиники поблизости. Приложение их не сохраняет и никуда не отправляет. Дальше действует политика конфиденциальности приложения карт.',
                 '**Служебные разрешения** (состояние сети, фоновая работа, удержание процессора) нужны системному планировщику Android для ежедневной автокопии. Доступа в интернет они не дают.'],
            ]),
            ('Фото и PDF-отчёт', [
                'Фото кошки выбирается через системное окно выбора фото: приложение получает только выбранный снимок и копирует его внутрь себя. PDF-отчёт для ветеринара создаётся на телефоне. Отправляете его вы сами через «Поделиться», кому и чем захотите.',
            ]),
            ('Письма в поддержку', [
                'Кнопка поддержки открывает ваше почтовое приложение с адресом %s. Если вы отправите письмо, разработчик получит ваш адрес почты и всё, что вы написали или приложили. Эти данные используются только для ответа вам, никому не передаются и удаляются по вашей просьбе.' % MAIL,
            ]),
            ('Удаление данных', [
                ['кошку и все её записи — «Удалить профиль» в карточке кошки;', 'все данные — удалите приложение или очистите его данные в настройках телефона;', 'файлы резервных копий — там, где вы их сохранили;', 'резервную копию Google — в настройках аккаунта Google.'],
            ]),
            ('Дети', [
                'Приложение предназначено для владельцев кошек и ни у кого не собирает данные, в том числе у детей.',
            ]),
            ('Ваши права', [
                'Если вы живёте в ЕС, вам доступны права по GDPR: узнать, какие данные о вас есть у разработчика, исправить или удалить их. Данных из приложения у разработчика нет. Если вы писали в поддержку, напишите на %s, и переписку удалят. Вы также вправе подать жалобу в надзорный орган по защите данных.' % MAIL,
            ]),
            ('Изменения политики', [
                'Если политика изменится, новая версия появится на этой странице с новой датой. Если приложение начнёт обращаться с данными иначе, политика будет обновлена до выхода такой версии.',
            ]),
            ('Контакты', [
                '%s — %s' % (NAME, MAIL),
            ]),
        ],
    }


def android_en():
    return {
        'title': 'Cat First Privacy Policy for Android',
        'short': [
            'The developer does not receive your data: the app has no server, no accounts, no analytics and no ads, and no internet access at all.',
            'Everything you enter about your cats is kept on your phone and in the backup files you save yourself.',
            'If Google backup is turned on on your phone, Android may keep the app\u2019s data in your encrypted Google backup. The developer has no access to it.',
        ],
        'sections': [
            ('Who the developer is', [
                'Cat First is an app for cat owners. It is developed and maintained by a private individual, %s. For any question about your data, write to %s.' % (NAME, MAIL),
            ]),
            ('What data the app holds', [
                'Only what you enter yourself:',
                ['your cats\u2019 profiles and photos;', 'medications, courses, vaccinations and vet visits;', 'weight, mood and notes, the symptom diary;', 'reminders and app settings.'],
                'No sign-up or account is needed. The app does not ask for your name, phone number, email address or any other data about you.',
            ]),
            ('Where it is kept', [
                'Inside the app on your phone. The Android app has no permission to access the internet, so it cannot send your data to the developer or anyone else.',
            ]),
            ('What the developer receives', [
                '**Nothing.** The developer does not collect, receive, store, process or sell your data, and does not share it with third parties. The app has no analytics, ads, crash reporting or other third-party services that collect data.',
                'The only exception is emails you choose to send to support (see below).',
            ]),
            ('Backups', [
                '**Backup file.** In Settings you can save a backup file or turn on a daily automatic backup. You choose where the file goes: the phone\u2019s storage, a memory card or a cloud folder such as Google Drive. It is kept there under that service\u2019s terms. The app does not send it anywhere.',
                '**Google backup.** If Google backup is turned on on your phone, Android itself saves the app\u2019s data (cats, records, photos, settings) to your encrypted backup in your Google account, under Google\u2019s terms, and restores it after a reinstall or on a new phone. This is done by the system, not by the app, and the developer has no access to it. Not included: the access to the automatic-backup folder, internal reminder bookkeeping and the local database copies on the phone. You can turn it off in the phone\u2019s settings: Google \u2192 Backup.',
            ]),
            ('Permissions', [
                ['**Notifications** \u2014 for medication, vaccination and visit reminders. Asked for when you turn on your first reminder.',
                 '**Run at startup** \u2014 to set the reminders again after the phone restarts.',
                 '**Location** (approximate and precise) \u2014 only when you tap \u201cFind clinics nearby\u201d. The coordinates are passed to the maps app on your phone (for example Google Maps) to find vet clinics near you. The app does not store or send them. The maps app\u2019s own privacy policy applies from there.',
                 '**Technical permissions** (network state, background work, keeping the processor awake) are needed by Android\u2019s scheduler for the daily automatic backup. They do not give internet access.'],
            ]),
            ('Photos and the PDF report', [
                'A cat\u2019s photo is chosen in the system photo picker: the app receives only the photo you pick and copies it inside itself. The PDF report for the vet is created on your phone; you send it yourself with Share, to whomever you like.',
            ]),
            ('Emails to support', [
                'The support button opens your email app with the address %s. If you send an email, the developer receives your email address and whatever you write or attach. It is used only to reply to you, is not shared with anyone and is deleted on request.' % MAIL,
            ]),
            ('Deleting your data', [
                ['a cat and all its records \u2014 \u201cDelete profile\u201d on the cat\u2019s card;', 'all data \u2014 delete the app or clear its data in the phone\u2019s settings;', 'backup files \u2014 wherever you saved them;', 'the Google backup \u2014 in your Google account settings.'],
            ]),
            ('Children', [
                'The app is meant for cat owners and collects no data from anyone, children included.',
            ]),
            ('Your rights', [
                'If you live in the EU, you have rights under the GDPR to know what data the developer holds about you and to have it corrected or deleted. The developer holds no data from the app. If you have written to support, email %s and the correspondence will be deleted. You may also lodge a complaint with a data protection authority.' % MAIL,
            ]),
            ('Changes to this policy', [
                'If this policy changes, the new version will be posted on this page with a new date. If the app ever starts handling data differently, the policy will be updated before that version is released.',
            ]),
            ('Contact', [
                '%s \u2014 %s' % (NAME, MAIL),
            ]),
        ],
    }


def ios_ru():
    p = android_ru()
    p['title'] = 'Политика конфиденциальности Cat First для iPhone и iPad'
    p['short'][0] = 'Разработчик не получает ваши данные: у приложения нет сервера, аккаунтов, аналитики и рекламы, и оно не отправляет данные в интернет.'
    p['short'][1] = 'Всё, что вы вводите о своих кошках, хранится на вашем устройстве и в файлах резервных копий, которые вы сохраняете сами.'
    p['short'][2] = 'Если на устройстве включена «Копия iCloud», iOS может сохранить данные приложения в вашей зашифрованной копии iCloud. Разработчик к ней доступа не имеет.'
    s = dict(p['sections'])
    s['Где хранятся данные'] = ['Внутри приложения на вашем iPhone или iPad. Приложение не отправляет данные ни разработчику, ни кому-либо ещё.']
    s['Резервные копии'] = [
        '**Файл резервной копии.** В Настройках вы можете создать файл копии и сохранить его, куда выберете: в «Файлы», на iCloud Drive, отправить себе через AirDrop. Можно также включить автоматическую копию: приложение само регулярно сохраняет файл копии туда, где вы её настроили. Файл хранится там по правилам этого места. Приложение никуда его не отправляет.',
        '**Копия iCloud.** Если на устройстве включена «Копия iCloud», iOS сама сохраняет данные приложения (кошки, записи, фото, настройки) в вашу зашифрованную копию iCloud по правилам Apple и возвращает их при восстановлении устройства. Это делает система, а не приложение. Разработчик к копии доступа не имеет. Отключить копию можно в настройках устройства: ваше имя → iCloud → «Копия iCloud».',
    ]
    s['Разрешения'] = [[
        '**Уведомления** — для напоминаний о лекарствах, прививках и визитах. Запрашиваются, когда вы включаете первое напоминание.',
        '**Календарь** — только если вы сами решите добавить напоминание в календарь. Событие сохраняется в вашем календаре. Если календарь синхронизируется с iCloud или другим сервисом, событие хранится там по правилам этого сервиса. Другие события календаря приложение не читает и никуда не передаёт.',
        '**Геопозиция** («при использовании») — только когда вы нажимаете «Найти клиники поблизости». Координаты передаются в Apple Карты, чтобы найти ветеринарные клиники поблизости. Приложение их не сохраняет и никуда не отправляет. Дальше действует политика конфиденциальности Apple.',
    ]]
    s['Фото и PDF-отчёт'] = ['Фото кошки выбирается через системное окно выбора фото: приложение получает только выбранный снимок и копирует его внутрь себя. PDF-отчёт для ветеринара создаётся на устройстве. Отправляете его вы сами через «Поделиться», кому и чем захотите.']
    s['Удаление данных'] = [['кошку и все её записи — удаление профиля в карточке кошки;', 'все данные — удалите приложение;', 'файлы резервных копий — там, где вы их сохранили;', 'копию iCloud — в настройках iCloud на устройстве.']]
    p['sections'] = [(h, s[h]) for h, _ in p['sections']]
    return p


def ios_en():
    p = android_en()
    p['title'] = 'Cat First Privacy Policy for iPhone and iPad'
    p['short'][0] = 'The developer does not receive your data: the app has no server, no accounts, no analytics and no ads, and it sends no data over the internet.'
    p['short'][1] = 'Everything you enter about your cats is kept on your device and in the backup files you save yourself.'
    p['short'][2] = 'If iCloud Backup is turned on on your device, iOS may keep the app\u2019s data in your encrypted iCloud backup. The developer has no access to it.'
    s = dict(p['sections'])
    s['Where it is kept'] = ['Inside the app on your iPhone or iPad. The app does not send your data to the developer or anyone else.']
    s['Backups'] = [
        '**Backup file.** In Settings you can create a backup file and save it wherever you choose: Files, iCloud Drive, or send it to yourself with AirDrop. You can also turn on an automatic backup: the app itself regularly saves a backup file to the place you set it up for. It is kept there under that service\u2019s terms. The app does not send it anywhere.',
        '**iCloud Backup.** If iCloud Backup is turned on on your device, iOS itself saves the app\u2019s data (cats, records, photos, settings) to your encrypted iCloud backup, under Apple\u2019s terms, and restores it when you restore the device. This is done by the system, not by the app, and the developer has no access to it. You can turn it off in Settings: your name \u2192 iCloud \u2192 iCloud Backup.',
    ]
    s['Permissions'] = [[
        '**Notifications** \u2014 for medication, vaccination and visit reminders. Asked for when you turn on your first reminder.',
        '**Calendar** \u2014 only if you choose to add a reminder to your calendar. The event is saved in your calendar; if your calendar syncs with iCloud or another service, it is kept there under that service\u2019s terms. The app does not read your other events or send them anywhere.',
        '**Location** (while using the app) \u2014 only when you tap \u201cFind clinics nearby\u201d. The coordinates are passed to Apple Maps to find vet clinics near you. The app does not store or send them. Apple\u2019s privacy policy applies from there.',
    ]]
    s['Photos and the PDF report'] = ['A cat\u2019s photo is chosen in the system photo picker: the app receives only the photo you pick and copies it inside itself. The PDF report for the vet is created on your device; you send it yourself with Share, to whomever you like.']
    s['Deleting your data'] = [['a cat and all its records \u2014 delete the profile on the cat\u2019s card;', 'all data \u2014 delete the app;', 'backup files \u2014 wherever you saved them;', 'the iCloud backup \u2014 in iCloud settings on your device.']]
    p['sections'] = [(h, s[h]) for h, _ in p['sections']]
    return p


# page labels (from make_policy.L)
L = {
    'ru': {'home': 'Главная', 'hub': 'Политика конфиденциальности', 'updated': 'Последнее обновление', 'short': 'Коротко', 'other': 'English version'},
    'en': {'home': 'Home', 'hub': 'Privacy Policy', 'updated': 'Last updated', 'short': 'In short', 'other': 'Русская версия'},
}


# the general page /ru|en/privacy/ (from make_policy.hub; the lead reworded by the owner on 08.12.2026:
# stored on the device or, if the user chooses, with Apple or Google; the developer does not receive, process or access it)
HUB = {
    'ru': {'title': 'Политика конфиденциальности',
           'lead': 'Cat First не собирает ваши данные: они хранятся на вашем устройстве или, если вы так выберете, в сервисах Apple или Google. Разработчик не получает и не обрабатывает ваши данные и не имеет к ним доступа. Выберите, на чём вы пользуетесь приложением.',
           'cards': {'android': ('Android', 'Приложение из Google Play'), 'ios': ('iPhone и iPad', 'Приложение из App Store')},
           'read': 'Читать'},
    'en': {'title': 'Privacy Policy',
           'lead': 'Cat First does not collect your data: it is stored on your device or, if you choose, with Apple or Google services. The developer does not receive or process your data and has no access to it. Choose where you use the app.',
           'cards': {'android': ('Android', 'The app from Google Play'), 'ios': ('iPhone and iPad', 'The app from App Store')},
           'read': 'Read'},
}
POLICIES = {('ru', 'android'): android_ru, ('en', 'android'): android_en, ('ru', 'ios'): ios_ru, ('en', 'ios'): ios_en}
