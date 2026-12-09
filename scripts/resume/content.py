"""Resume copy for the public frontend and private fullstack editions."""

EN = {'lang': 'en',
 'file': 'resume-en.pdf',
 'name': 'Dmitry Shamal',
 'role': 'Senior Frontend Engineer',
 'contacts': ['Saint Petersburg, Russia (UTC+3)',
              'Remote, office or relocation',
              'digr98@gmail.com',
              'Telegram: @no_sugar_daddy',
              'dsham.me'],
 'sections': {'profile': 'Profile',
              'skills': 'Technical skills',
              'experience': 'Professional experience',
              'personal': 'Personal projects',
              'education': 'Education and languages'},
 'profile': 'Frontend engineer with 7+ years of professional experience, specializing in React, TypeScript '
            'and Next.js. At PIK Digital, I extracted the property map and mortgage calculator into '
            'modules reused across repositories. At Open Builders, I led frontend teams of 2–3 and shipped '
            'applications as the sole frontend developer. For Earn, I implemented per-second reward '
            'calculations on the client to work within backend capacity limits.',
 'skills': [('Frontend',
             'React, TypeScript, Next.js, JavaScript, Vue.js, Vite, HTML5, CSS3, SCSS, CSS Modules, '
             'Tailwind CSS'),
            ('Architecture and UI',
             'component architecture, micro-frontends, shared npm packages, UI Kit, Storybook, SSR, SEO, '
             'mobile-first'),
            ('State and data', 'Zustand, Redux Toolkit, Pinia, TanStack Query, REST API, WebSocket'),
            ('Infrastructure',
             'Git, GitHub, GitLab, CI/CD (GitHub Actions), Docker, Sentry, Playwright (e2e tests), Vercel, '
             'DigitalOcean'),
            ('Additional backend skills',
             'NestJS, BFF, Go, Python (aiogram), SQL, SQLite, PostgreSQL (basic)')],
 'key_projects': 'Key projects:',
 'jobs': [{'company': 'Open Builders',
           'role': 'Senior Frontend Engineer',
           'dates': 'May 2024 – Nov 2026',
           'summary': 'Led teams of 2–3 frontend developers or owned the frontend independently. Built '
                      'Telegram Mini Apps in the TON ecosystem, including products reaching 200–300k '
                      'weekly active users.',
           'bullets': ['Built the frontend of several applications from scratch, including architecture '
                       'and state management. Worked across multiple projects and shipped in time for '
                       'scheduled public launches.',
                       'Initiated a React/TypeScript UI Kit with theming and Storybook, published as an '
                       'npm package and adopted in Collab Tool. github.com/OpenBuilders/ui-kit-public',
                       'Reviewed merge requests within the frontend team; reworked applications as '
                       'business models changed.',
                       'Integrated TON wallets and smart contracts, including direct on-chain interactions '
                       'without a backend API.'],
           'projects': [('Earn',
                         'Built the entire frontend for a product with about 100,000 users. Moved '
                         'per-second reward calculations to the client, using leaderboard position and '
                         'wallet balance. t.me/earn'),
                        ('Sticker Pack',
                         'Built collection launch and purchase flows and covered them with Playwright '
                         'end-to-end tests. During launches, the service peaked at over 10,000 purchase '
                         'requests per second. t.me/sticker_bot'),
                        ('Void Game',
                         'multiplayer game on Not Games (React, WebSocket). Took over the frontend as the '
                         'sole developer and launched a new season: skins, new rewards and new game modes. '
                         't.me/VoidNotHereBot')]},
          {'company': 'PIK Digital',
           'role': 'Middle Frontend Developer',
           'dates': 'May 2021 – May 2024',
           'summary': 'Large real estate platform for finding, comparing and buying homes (pik.ru); '
                      'frontend team of 5–6. React, Next.js, TypeScript, Redux.',
           'bullets': ['Extracted the mortgage calculator and the property map into shared npm packages '
                       'and micro-frontends reused across several repositories.',
                       'Contributed to the pik.ru redesign; developed the interactive property map across '
                       'all residential complexes with search, filters and layers for infrastructure and '
                       'nearby places.',
                       'Updated the mortgage calculator to support new subsidized interest rates and '
                       'purchase terms.',
                       'Configured server-side rendering (SSR) and contributed to SEO improvements; pik.ru '
                       'reached and held the top 3 for target search queries for the first time.']},
          {'company': 'ORCA.codes',
           'role': 'Middle Frontend Developer (part-time)',
           'dates': 'Nov 2023 – Mar 2024',
           'bullets': ['Built the interfaces and product functionality of a dental equipment marketplace '
                       'from scratch.']},
          {'company': 'GELSTER',
           'role': 'Web Developer',
           'dates': 'Jul 2019 – May 2021',
           'bullets': ['Built a commercial proposal tool that let sales managers prepare proposals during '
                       'the call with a client instead of afterwards.',
                       'Sole developer: built the corporate website for product selection and purchase '
                       'enquiries and redesigned the existing site.']}],
 'personal': [('Vecherly',
               'AI-powered media search and recommendations for films, series and videos across platforms: '
               'search by title, ask the AI assistant or get a random pick. React, TypeScript, Go, PWA. '
               'vecherly.online'),
              ('Sumnio',
               'Launched a news aggregator for Telegram, YouTube and RSS. Users customize their feeds with spaces and filters to read news on their own terms. Built a Go HTTP API with authentication, '
               'source sync and SQLite storage. Integrated DeepSeek for post classification, filtering and '
               'digests, with result caching and token usage tracking. Vue 3, TypeScript, PWA. sumnio.app'),
              ('ShareAny',
               'Built a Python/aiogram bot that downloads media from links and sends it to Telegram chats, '
               'including via inline mode. Added a SQLite cache of file_id, per-user rate limits and '
               'Docker deployment via GitHub Actions with a healthcheck. t.me/shareany_bot')],
 'education': [('Saint Petersburg State University of Aerospace Instrumentation (SUAI)',
                '2015 – 2019',
                'Institute of Information Systems and Information Security; Infocommunication Technologies '
                'and Communication Systems.')],
 'languages': 'Russian – native · English – B1, working proficiency: written communication, calls, '
              'technical documentation'}

EN_FULLSTACK_PROFILE = ('Frontend engineer with 7+ years of professional experience, specializing in React, TypeScript '
 'and Next.js. At Open Builders, I worked on the Not Games backend for frontend (BFF) and '
 'contributed to its migration from NestJS to Go. For my own project Sumnio, I built a Go HTTP API '
 'with authentication, source synchronization and SQLite storage. For ShareAny, I built a Python '
 'bot and set up deployment with GitHub Actions and Docker.')

RU = {'lang': 'ru',
 'file': 'resume-ru.pdf',
 'name': 'Дмитрий Шамаль',
 'role': 'Senior Frontend Engineer',
 'contacts': ['Санкт-Петербург (МСК)',
              'Удалёнка, офис или релокация',
              'digr98@gmail.com',
              'Telegram: @no_sugar_daddy',
              'dsham.me'],
 'sections': {'profile': 'Профиль',
              'skills': 'Технические навыки',
              'experience': 'Опыт работы',
              'personal': 'Собственные проекты',
              'education': 'Образование и языки'},
 'profile': 'Более 7 лет в коммерческой frontend-разработке. Основной стек — React, TypeScript и Next.js. '
            'На pik.ru вынес карту недвижимости и ипотечный калькулятор в модули для повторного '
            'использования в нескольких репозиториях. В Open Builders руководил frontend-командой из 2–3 '
            'человек и самостоятельно выпускал приложения. В Earn реализовал посекундный расчёт наград на '
            'клиенте при ограниченной мощности серверной части.',
 'skills': [('Frontend',
             'React, TypeScript, Next.js, JavaScript, Vue.js, Vite, HTML5, CSS3, SCSS, CSS Modules, '
             'Tailwind CSS'),
            ('Архитектура и UI',
             'компонентная архитектура, микрофронтенды, общие npm-пакеты, UI Kit, Storybook, SSR, SEO, '
             'mobile-first'),
            ('Состояние и данные', 'Zustand, Redux Toolkit, Pinia, TanStack Query, REST API, WebSocket'),
            ('Инфраструктура',
             'Git, GitHub, GitLab, CI/CD (GitHub Actions), Docker, Sentry, Playwright (e2e-тесты), Vercel, '
             'DigitalOcean'),
            ('Backend (дополнительно)',
             'NestJS, BFF, Go, Python (aiogram), SQL, SQLite, PostgreSQL (базовый уровень)')],
 'key_projects': 'Ключевые проекты:',
 'jobs': [{'company': 'Open Builders',
           'role': 'Senior Frontend Engineer',
           'dates': 'май 2024 – ноябрь 2026',
           'summary': 'Руководил frontend-командами из 2–3 человек или самостоятельно отвечал за весь '
                      'frontend продукта. Разрабатывал Telegram Mini Apps в экосистеме TON, в том числе '
                      'продукты с аудиторией 200–300 тыс. активных пользователей в неделю.',
           'bullets': ['Самостоятельно разрабатывал frontend нескольких приложений с нуля: архитектуру, '
                       'интерфейсы, управление состоянием. Работал над несколькими проектами и выпускал их '
                       'к публичным запускам.',
                       'Инициировал React/TypeScript UI Kit с темизацией и Storybook, опубликовал '
                       'npm-пакет, внедрил в Collab Tool. github.com/OpenBuilders/ui-kit-public',
                       'Ревьюил merge requests во frontend-команде; перерабатывал приложения при смене '
                       'бизнес-модели.',
                       'Интегрировал TON-кошельки и смарт-контракты, в том числе прямое взаимодействие с '
                       'блокчейном без backend API.'],
           'projects': [('Earn',
                         'Самостоятельно разработал frontend продукта с аудиторией около 100 тыс. '
                         'пользователей. Перенёс посекундный расчёт наград на клиент с учётом позиции в '
                         'рейтинге и баланса кошелька. t.me/earn'),
                        ('Sticker Pack',
                         'Разработал интерфейсы запуска коллекций и покупки стикеров. Покрыл ключевые '
                         'сценарии e2e-тестами на Playwright. Во время запусков сервис получал более 10 '
                         'тыс. запросов на покупку в секунду. t.me/sticker_bot'),
                        ('Void Game',
                         'многопользовательская игра на платформе Not Games (React, WebSocket). Принял '
                         'frontend как единственный разработчик и запустил новый сезон: скины, новые '
                         'награды и игровые режимы. t.me/VoidNotHereBot')]},
          {'company': 'ПИК Digital',
           'role': 'Middle Frontend Developer',
           'dates': 'май 2021 – май 2024',
           'summary': 'Крупная платформа для поиска, выбора и покупки недвижимости (pik.ru); '
                      'frontend-команда из 5–6 человек. React, Next.js, TypeScript, Redux.',
           'bullets': ['Вынес ипотечный калькулятор и карту в общие npm-пакеты и микрофронтенды, которые '
                       'переиспользуются в нескольких репозиториях.',
                       'Участвовал в редизайне pik.ru; развивал интерактивную карту объектов по всем ЖК с '
                       'поиском, фильтрами и слоями инфраструктуры и мест поблизости.',
                       'Обновил калькулятор ипотеки под новые льготные ставки и условия покупки.',
                       'Настраивал серверный рендеринг (SSR) и участвовал в SEO-оптимизации; pik.ru '
                       'впервые вышел и закрепился в топ-3 по целевым поисковым запросам.']},
          {'company': 'ORCA.codes',
           'role': 'Middle Frontend Developer (part-time)',
           'dates': 'ноябрь 2023 – март 2024',
           'bullets': ['С нуля разработал интерфейсы и продуктовую функциональность маркетплейса '
                       'стоматологического оборудования.']},
          {'company': 'GELSTER',
           'role': 'Web Developer',
           'dates': 'июль 2019 – май 2021',
           'bullets': ['Создал инструмент для коммерческих предложений: менеджеры стали готовить КП прямо '
                       'во время разговора с клиентом, а не после.',
                       'Единственный разработчик: разработал сайт для выбора товаров и заявок на покупку, '
                       'выполнил редизайн существующего сайта.']}],
 'personal': [('Vecherly',
               'AI-поиск медиа и подбор фильмов, сериалов и видео с разных платформ: поиск по названию, '
               'AI-ассистент или случайный выбор. React, TypeScript, Go, PWA. vecherly.online'),
              ('Sumnio',
               'Запустил агрегатор новостей из Telegram, YouTube и RSS. Пользователи настраивают ленты под себя: создают пространства и фильтруют публикации, чтобы читать новости так, как им удобно. Разработал HTTP API на Go: авторизацию, '
               'синхронизацию источников и хранение в SQLite. Подключил DeepSeek для классификации постов, '
               'фильтрации и сводок, добавил кэш результатов и учёт токенов. Vue 3, TypeScript, PWA. sumnio.app'),
              ('ShareAny',
               'Разработал бота на Python/aiogram для скачивания медиа по ссылкам и отправки в чаты '
               'Telegram, в том числе через inline-режим. Добавил кэш file_id в SQLite, ограничения '
               'запросов и деплой в Docker через GitHub Actions с healthcheck. t.me/shareany_bot')],
 'education': [('ГУАП (Санкт-Петербургский государственный университет аэрокосмического приборостроения)',
                '2015 – 2019',
                'Институт информационных систем и защиты информации; инфокоммуникационные технологии и '
                'системы связи.')],
 'languages': 'Русский – родной · Английский – B1, рабочий уровень: переписка, созвоны, техническая '
              'документация'}

RU_FULLSTACK_PROFILE = ('Более 7 лет в коммерческой frontend-разработке. Основной стек — React, TypeScript и Next.js. В '
 'Open Builders работал с BFF платформы Not Games и участвовал в его переносе с NestJS на Go. В '
 'собственном проекте Sumnio разработал HTTP API на Go с авторизацией, синхронизацией источников и '
 'хранением данных в SQLite. Для ShareAny разработал бота на Python и настроил деплой через GitHub '
 'Actions и Docker.')

RESUMES = [EN, RU]


def fullstack_resume(resume, profile):
    projects = resume['personal']
    return {
        **resume,
        'role': 'Frontend / Fullstack Engineer',
        'file': f"resume-fullstack-{resume['lang']}.pdf",
        'profile': profile,
        'personal': [projects[1], projects[2], projects[0]],
    }


FULLSTACK_RESUMES = [fullstack_resume(EN, EN_FULLSTACK_PROFILE), fullstack_resume(RU, RU_FULLSTACK_PROFILE)]
