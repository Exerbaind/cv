"""Resume text for the PDF versions (EN and RU).

Edit the text here, then run `bun run resume` to rebuild public/resume-*.pdf.
Links are written out as visible text on purpose: ATS parsers and AI screeners
read the text layer and drop hidden hyperlink targets.
"""

EN = {
    'lang': 'en',
    'file': 'resume-en.pdf',
    'name': 'Dmitry Shamal',
    'role': 'Senior Frontend / Fullstack Developer',
    'contacts': [
        'Saint Petersburg, Russia (UTC+3)',
        'Remote, office or relocation',
        'digr98@gmail.com',
        'Telegram: @no_sugar_daddy',
        'dsham.me',
    ],
    'sections': {
        'profile': 'Profile',
        'skills': 'Technical skills',
        'experience': 'Professional experience',
        'personal': 'Personal projects',
        'education': 'Education and languages',
    },
    'profile': (
        'I have 7+ years of commercial frontend experience with React and TypeScript. I build Telegram '
        'Mini Apps with up to 200–300k weekly active users. I built applications from scratch and took over '
        'existing products, including the frontend of a multiplayer game before a new season launch. '
        'I build Go APIs and Python bots for personal projects, work with NestJS and have basic PostgreSQL skills. '
        'I integrate LLMs for content search, filtering and digests. I use AI agents Claude Code and OpenAI Codex '
        'to explore code, debug and develop features.'
    ),
    'skills': [
        ('Frontend', 'JavaScript, TypeScript, React, Next.js, Vue.js, Vite, HTML5, CSS3, SCSS, CSS Modules, Tailwind CSS'),
        ('State and data', 'Zustand, Redux Toolkit, Pinia, TanStack Query, REST API, WebSocket'),
        ('Architecture and UI', 'component architecture, micro-frontends, shared npm packages, UI Kit, Storybook, '
         'SSR, SEO, mobile-first'),
        ('Web3 and Telegram', 'Telegram Mini Apps, Telegram Bot API, TON, TonConnect, NFT, smart contract integration'),
        ('Additional backend skills', 'NestJS, BFF, Go, Python (aiogram), SQL, SQLite, PostgreSQL (basic)'),
        ('Infrastructure', 'Git, GitHub, GitLab, CI/CD (GitHub Actions), Docker, Sentry, Playwright (e2e tests), Vercel, DigitalOcean'),
        ('AI / LLM', 'LLM features in personal projects. AI agents: Claude Code, OpenAI Codex (code analysis, debugging, features). '
         'Pen.dev (interface design)'),
    ],
    'key_projects': 'Key projects:',
    'jobs': [
        {
            'company': 'Open Builders',
            'role': 'Senior Frontend Developer',
            'dates': 'May 2024 – Present',
            'summary': (
                'Telegram Mini Apps in the TON ecosystem with up to 200–300k weekly active users (Telegram WAU). Frontend lead in teams '
                'of 2–3 frontend developers or sole frontend developer, depending on the product.'
            ),
            'bullets': [
                'Built the frontend of several applications from scratch, including architecture and state management. '
                'Worked across multiple projects and shipped in time for scheduled public launches.',
                'Moved load-heavy logic to the client when backend capacity was limited: in Earn, real-time '
                'per-second reward calculation based on leaderboard position and wallet token balance.',
                'Integrated TON wallets and smart contracts, including direct on-chain interactions without a '
                'backend API.',
                'Reviewed merge requests within the frontend team; reworked applications as business models changed.',
                'Worked with the Not Games BFF and its migration from NestJS to Go. Used CI pipelines and Sentry '
                'error monitoring in day-to-day delivery.',
                'Initiated a React/TypeScript UI Kit with theming and Storybook, published as an npm package and '
                'adopted in Collab Tool. github.com/OpenBuilders/ui-kit-public',
            ],
            'projects': [
                ('Sticker Pack', 'Marketplace for Telegram stickers that can later be minted as NFTs, up to 200–300k weekly active users. 40+ collections from major '
                 'partners and 100+ from users, about 50 of them minted as NFTs on TON. Built timed collection '
                 'launches, sales mechanics, purchases, transfers, minting and burning; launches peaked at 10,000+ '
                 'purchase requests per second, with 5,000–10,000 stickers selling out in 10–30 seconds. Covered key '
                 'purchase and launch flows with Playwright e2e tests. t.me/sticker_bot'),
                ('Not Games', 'Telegram gaming platform from the creators of Notcoin, up to 200–300k weekly active users: shared player '
                 'profile, achievements, cross-game inventory and an internal marketplace. Developed achievements, '
                 'items, marketplace and profile customization. t.me/notgames_bot'),
                ('Earn', 'token distribution campaigns, ~100k users. Built the entire frontend, including real-time '
                 'reward calculation on the client; set up Playwright e2e tests. t.me/earn'),
                ('Void Game', 'multiplayer game on Not Games (React, WebSocket). Took over the frontend as the sole '
                 'developer and launched a new season: skins, new rewards and new game modes. t.me/VoidNotHereBot'),
                ('Access Tool', 'open-source service controlling access to private Telegram groups and channels '
                 'through digital assets. Built the entire frontend. github.com/OpenBuilders/access-tool'),
                ('Community', 'task and campaign platform connecting projects and users in Telegram and TON. Added '
                 'new task types, paid tasks, navigation and filtering, and redesigned the interface.'),
                ('Open Builders website', 'company landing page. Built it on my own: a hero with a phone mockup '
                 'cycling through screens of the team’s apps and a showcase of its products. openbuilders.xyz'),
            ],
        },
        {
            'company': 'ORCA.codes',
            'role': 'Middle Frontend Developer (part-time)',
            'dates': 'Nov 2023 – Mar 2024',
            'bullets': [
                'Built the interfaces and product functionality of a dental equipment marketplace from scratch.',
            ],
        },
        {
            'company': 'PIK Digital',
            'role': 'Middle Frontend Developer',
            'dates': 'May 2021 – May 2024',
            'summary': 'Large real estate platform for finding, comparing and buying homes (pik.ru); frontend team '
                       'of 5–6. React, Next.js, TypeScript, Redux.',
            'bullets': [
                'Contributed to the pik.ru redesign; developed the interactive property map across all residential '
                'complexes with search, filters and layers for infrastructure and nearby places.',
                'Extracted the mortgage calculator and the property map into shared npm packages and '
                'micro-frontends reused across several repositories.',
                'Updated the mortgage calculator to support new subsidized interest rates and purchase terms.',
                'Configured server-side rendering (SSR) and contributed to SEO improvements; pik.ru reached and held '
                'the top 3 for target search queries for the first time.',
            ],
        },
        {
            'company': 'GELSTER',
            'role': 'Web Developer',
            'dates': 'Jul 2019 – May 2021',
            'bullets': [
                'Sole developer: built the corporate website for product selection and purchase enquiries and '
                'redesigned the existing site.',
                'Built a commercial proposal tool that let sales managers prepare proposals during the call with a '
                'client instead of afterwards.',
            ],
        },
    ],
    'personal': [
        ('ShareAny', 'Built a Python/aiogram bot that downloads media from links and sends it to Telegram chats, '
         'including via inline mode. Added a SQLite cache of file_id, per-user rate limits and Docker deployment '
         'via GitHub Actions with a healthcheck. Built with Claude Code. t.me/shareany_bot'),
        ('Vecherly', 'AI-powered media search and recommendations for films, series and videos across platforms: search by title, ask the AI '
         'assistant or get a random pick. React, TypeScript, Go, PWA. vecherly.online'),
        ('Sumnio (in development)', 'Reader combining Telegram, YouTube and websites. Built a Go HTTP API with '
         'authentication, source sync and SQLite storage. Integrated DeepSeek for post classification, filtering '
         'and digests, with result caching and token usage tracking. Vue 3, TypeScript, PWA.'),
    ],
    'education': [
        ('Saint Petersburg State University of Aerospace Instrumentation (SUAI)', '2015 – 2019',
         'Institute of Information Systems and Information Security; Infocommunication Technologies and '
         'Communication Systems.'),
    ],
    'languages': 'Russian – native · English – B1, working proficiency: written communication, calls, '
                 'technical documentation',
}

RU = {
    'lang': 'ru',
    'file': 'resume-ru.pdf',
    'name': 'Дмитрий Шамаль',
    'role': 'Senior Frontend / Fullstack Developer',
    'contacts': [
        'Санкт-Петербург (МСК)',
        'Удалёнка, офис или релокация',
        'digr98@gmail.com',
        'Telegram: @no_sugar_daddy',
        'dsham.me',
    ],
    'sections': {
        'profile': 'Профиль',
        'skills': 'Технические навыки',
        'experience': 'Опыт работы',
        'personal': 'Собственные проекты',
        'education': 'Образование и языки',
    },
    'profile': (
        'Больше 7 лет коммерческого опыта во frontend на React и TypeScript. Разрабатываю Telegram '
        'Mini Apps с аудиторией до 200–300 тыс. активных пользователей в неделю. Создавал приложения '
        'с нуля и продолжал работу над существующими продуктами, в том числе принял frontend '
        'многопользовательской игры перед запуском нового сезона. В своих проектах разрабатываю Go API '
        'и Python-ботов, подключаю LLM для поиска контента, фильтрации '
        'и сводок. AI-агенты Claude Code и OpenAI Codex помогают разбираться в коде, исправлять ошибки '
        'и разрабатывать фичи.'
    ),
    'skills': [
        ('Frontend', 'JavaScript, TypeScript, React, Next.js, Vue.js, Vite, HTML5, CSS3, SCSS, CSS Modules, Tailwind CSS'),
        ('Состояние и данные', 'Zustand, Redux Toolkit, Pinia, TanStack Query, REST API, WebSocket'),
        ('Архитектура и UI', 'компонентная архитектура, микрофронтенды, общие npm-пакеты, UI Kit, Storybook, '
         'SSR, SEO, mobile-first'),
        ('Web3 и Telegram', 'Telegram Mini Apps, Telegram Bot API, TON, TonConnect, NFT, интеграция смарт-контрактов'),
        ('Backend (дополнительно)', 'NestJS, BFF, Go, Python (aiogram), SQL, SQLite, PostgreSQL (базовый уровень)'),
        ('Инфраструктура', 'Git, GitHub, GitLab, CI/CD (GitHub Actions), Docker, Sentry, Playwright (e2e-тесты), Vercel, DigitalOcean'),
        ('AI / LLM', 'LLM в собственных проектах. AI-агенты: Claude Code, OpenAI Codex (разбор кода, отладка, фичи). '
         'Pen.dev (дизайн интерфейсов)'),
    ],
    'key_projects': 'Ключевые проекты:',
    'jobs': [
        {
            'company': 'Open Builders',
            'role': 'Senior Frontend Developer',
            'dates': 'май 2024 – настоящее время',
            'summary': (
                'Telegram Mini Apps в экосистеме TON с аудиторией до 200–300 тыс. активных пользователей в неделю (WAU по статистике Telegram). В зависимости '
                'от проекта руковожу frontend-командой из 2–3 человек или работаю единственным frontend-разработчиком.'
            ),
            'bullets': [
                'Самостоятельно разрабатывал frontend нескольких приложений с нуля: архитектуру, интерфейсы, '
                'управление состоянием. Работал над несколькими проектами и выпускал их к публичным запускам.',
                'Переносил нагруженную логику на клиент, когда мощностей backend не хватало. В Earn реализовал расчёт '
                'награды каждую секунду в зависимости от места в рейтинге и баланса токенов в кошельке.',
                'Интегрировал TON-кошельки и смарт-контракты, в том числе прямое взаимодействие с блокчейном '
                'без backend API.',
                'Ревьюил merge requests во frontend-команде; перерабатывал приложения при смене бизнес-модели.',
                'Работал с BFF Not Games и его переводом с NestJS на Go. Использовал CI-пайплайны '
                'и мониторинг ошибок в Sentry.',
                'Инициировал React/TypeScript UI Kit с темизацией и Storybook, опубликовал npm-пакет, внедрил '
                'в Collab Tool. github.com/OpenBuilders/ui-kit-public',
            ],
            'projects': [
                ('Sticker Pack', 'Маркетплейс Telegram-стикеров с возможностью последующего минта в NFT, до 200–300 тыс. WAU. 40+ коллекций от '
                 'крупных партнёров и 100+ от пользователей, около 50 выпущены как NFT в TON. Разрабатывал запуски '
                 'коллекций по расписанию, механики продаж, покупку, передачу, минтинг и сжигание; на запусках — '
                 'пики 10 000+ запросов на покупку в секунду, 5–10 тыс. стикеров раскупались за 10–30 секунд. Покрыл '
                 'ключевые сценарии покупки и запусков e2e-тестами на Playwright. t.me/sticker_bot'),
                ('Not Games', 'игровая платформа в Telegram от создателей Notcoin, до 200–300 тыс. WAU: единый '
                 'профиль игрока, достижения, общий инвентарь для нескольких игр, внутренний маркетплейс. '
                 'Разрабатывал достижения, предметы, маркетплейс и кастомизацию профиля. t.me/notgames_bot'),
                ('Earn', 'кампании распределения токенов, ~100 тыс. пользователей. Frontend разработал полностью, '
                 'включая расчёт наград в реальном времени на клиенте; настроил e2e-тесты на Playwright. t.me/earn'),
                ('Void Game', 'многопользовательская игра на платформе Not Games (React, WebSocket). Принял frontend '
                 'как единственный разработчик и запустил новый сезон: скины, новые награды и игровые режимы. '
                 't.me/VoidNotHereBot'),
                ('Access Tool', 'открытый сервис правил доступа в приватные группы и каналы Telegram по цифровым '
                 'активам. Frontend разработал полностью самостоятельно. github.com/OpenBuilders/access-tool'),
                ('Community', 'платформа заданий и кампаний, которая связывает проекты и пользователей в Telegram '
                 'и TON. Добавил новые типы и платные задания, навигацию и фильтрацию, выполнил редизайн.'),
                ('Сайт Open Builders', 'лендинг компании. Собрал самостоятельно: первый экран с мокапом телефона, '
                 'где сменяются экраны приложений команды, и витрина продуктов. openbuilders.xyz'),
            ],
        },
        {
            'company': 'ORCA.codes',
            'role': 'Middle Frontend Developer (part-time)',
            'dates': 'ноябрь 2023 – март 2024',
            'bullets': [
                'С нуля разработал интерфейсы и продуктовую функциональность маркетплейса стоматологического оборудования.',
            ],
        },
        {
            'company': 'ПИК Digital',
            'role': 'Middle Frontend Developer',
            'dates': 'май 2021 – май 2024',
            'summary': 'Крупная платформа для поиска, выбора и покупки недвижимости (pik.ru); frontend-команда '
                       'из 5–6 человек. React, Next.js, TypeScript, Redux.',
            'bullets': [
                'Участвовал в редизайне pik.ru; развивал интерактивную карту объектов по всем ЖК с поиском, '
                'фильтрами и слоями инфраструктуры и мест поблизости.',
                'Вынес ипотечный калькулятор и карту в общие npm-пакеты и микрофронтенды, которые '
                'переиспользуются в нескольких репозиториях.',
                'Обновил калькулятор ипотеки под новые льготные ставки и условия покупки.',
                'Настраивал серверный рендеринг (SSR) и участвовал в SEO-оптимизации; pik.ru впервые вышел '
                'и закрепился в топ-3 по целевым поисковым запросам.',
            ],
        },
        {
            'company': 'GELSTER',
            'role': 'Web Developer',
            'dates': 'июль 2019 – май 2021',
            'bullets': [
                'Единственный разработчик: разработал сайт для выбора товаров и заявок на покупку, выполнил '
                'редизайн существующего сайта.',
                'Создал инструмент для коммерческих предложений: менеджеры стали готовить КП прямо во время '
                'разговора с клиентом, а не после.',
            ],
        },
    ],
    'personal': [
        ('ShareAny', 'Разработал бота на Python/aiogram для скачивания медиа по ссылкам и отправки в чаты Telegram, '
         'в том числе через inline-режим. Добавил кэш file_id в SQLite, ограничения запросов и деплой в Docker '
         'через GitHub Actions с healthcheck. Разработан с Claude Code. t.me/shareany_bot'),
        ('Vecherly', 'AI-поиск медиа и подбор фильмов, сериалов и видео с разных платформ: поиск по названию, AI-ассистент '
         'или случайный выбор. React, TypeScript, Go, PWA. vecherly.online'),
        ('Sumnio (в разработке)', 'Читалка с общей лентой Telegram, YouTube и сайтов. Разработал HTTP API на Go: '
         'авторизацию, синхронизацию источников и хранение в SQLite. Подключил DeepSeek для классификации постов, '
         'фильтрации и сводок, добавил кэш результатов и учёт токенов. Vue 3, TypeScript, PWA.'),
    ],
    'education': [
        ('ГУАП (Санкт-Петербургский государственный университет аэрокосмического приборостроения)', '2015 – 2019',
         'Институт информационных систем и защиты информации; инфокоммуникационные технологии и системы связи.'),
    ],
    'languages': 'Русский – родной · Английский – B1, рабочий уровень: переписка, созвоны, '
                 'техническая документация',
}

RESUMES = [EN, RU]
