from __future__ import annotations

SOUMATOME_DATA = {
    "pacing_guide": {
        "title": "Soumatome-Style Daily Pacing Roadmap",
        "subtitle": "1–2 focused pages per day (15–20 min). Built for English/Japanese/Chinese speakers moving from Sejong 1–3 & Vitamin 1–2 into TOPIK II.",
        "current_beacon": {
            "day_id": "t2-w3-d1",
            "label": "Halfway Sejong 3 (Your Current Spot)",
            "advice": "Skim TOPIK 1 & TOPIK 2 Weeks 1–2 as a 5-min speed-check, then start daily deep study at TOPIK 2 · Week 3, Day 1 alongside 1 short Reading passage per day.",
        },
        "tracks": [
            {
                "id": "topik1",
                "badge": "TOPIK 1",
                "title": "TOPIK I · Level 1 (Foundations)",
                "textbooks": "Sejong 1–2 · Vitamin Korean 1",
                "pace": "2 Weeks · 10 Daily Spreads · ~15 min/day",
                "vocab_target": "~800 core words",
                "goal": "Master particle nuance (은/는 vs 이/가), tenses, negation, basic connectors, and noun modifiers.",
            },
            {
                "id": "topik2",
                "badge": "TOPIK 2",
                "title": "TOPIK I · Level 2 (Elementary-Intermediate)",
                "textbooks": "Sejong 2–3 (Dream Sower) · Vitamin Korean 2",
                "pace": "4 Weeks · 12 Daily Spreads · ~20 min/day",
                "vocab_target": "~1,800 words",
                "goal": "Conquer Sejong 3: guesses, state changes, soft endings (-거든요/-네요), habits, and indirect quotation (-대요).",
            },
            {
                "id": "topik34",
                "badge": "TOPIK 3–4",
                "title": "TOPIK II · Level 3–4 Bridge",
                "textbooks": "Sejong 4 · Vitamin Korean 3",
                "pace": "2 Weeks · 6 Daily Spreads · ~25 min/day",
                "vocab_target": "~3,500 words",
                "goal": "Handle TOPIK II essays & news: negative causes (-느라고/-는 바람에), conditions (-기만 하면 되다), nuances (-다니/-나 마나).",
            },
        ],
    },
    "levels": [
        {
            "id": "topik1",
            "badge": "TOPIK 1",
            "title": "TOPIK 1 · Core Foundations",
            "textbooks": "Sejong 1–2 · Vitamin Korean 1",
            "weeks": [
                {
                    "id": "t1-w1",
                    "title": "Week 1 · Sentence Skeleton, Particles & Negation",
                    "days": [
                        {
                            "id": "t1-w1-d1",
                            "day_label": "Day 1",
                            "title": "Identity, Topic vs Subject & Copula",
                            "textbook_ref": "Sejong 1 Ch 1–2 · Vitamin 1 Ch 1",
                            "est_minutes": 15,
                            "summary": "If you know Japanese は vs が, Korean 은/는 vs 이/가 is almost a 1:1 mirror!",
                            "grammar": [
                                {
                                    "id": "g-ieyo",
                                    "pattern": "N-이에요/예요 & N-이/가 아니다",
                                    "meaning": "To be N / To NOT be N",
                                    "conjugation": "Consonant + 이에요 / Vowel + 예요 · Neg: N-이/가 아니에요",
                                    "jp_cn": "JP: 〜です / 〜ではありません · CN: 是 / 不是",
                                    "nuance": "Unlike English 'not', 아니다 ALWAYS requires the subject particle 이/가 before it!",
                                    "examples": [
                                        {"ko": "저는 회사원이에요.", "romaja": "jeo-neun hoe-sa-won-i-e-yo.", "en": "I am an office worker.", "jp_cn": "会社員 (회사원) = かいしゃいん"},
                                        {"ko": "이것은 커피가 아니에요.", "romaja": "i-geo-seun keo-pi-ga a-ni-e-yo.", "en": "This is not coffee.", "jp_cn": "コーヒーではありません"},
                                    ],
                                },
                                {
                                    "id": "g-eunneun-iga",
                                    "pattern": "N-은/는 vs N-이/가",
                                    "meaning": "Topic/Contrast marker vs Subject/New-info marker",
                                    "conjugation": "Consonant + 은 / 이 · Vowel + 는 / 가",
                                    "jp_cn": "JP: は (은/는) vs が (이/가) — nearly identical!",
                                    "nuance": "Use 은/는 for known topics, general facts, or contrast ('A is..., but B is...'). Use 이/가 for new info, answering 'who/what?', or before 있다/없다/아니다.",
                                    "examples": [
                                        {"ko": "일본어는 쉬운데 한국어는 조금 어려워요.", "romaja": "il-bo-neo-neun swi-un-de han-gu-geo-neun jo-geum eo-ryeo-wo-yo.", "en": "Japanese is easy, but Korean is a bit hard.", "jp_cn": "Contrast は…は…"},
                                        {"ko": "비가 와요.", "romaja": "bi-ga wa-yo.", "en": "It is raining.", "jp_cn": "雨が降っています (neutral observation → が)"},
                                    ],
                                },
                                {
                                    "id": "g-e-eseo",
                                    "pattern": "Place-에 vs Place-에서",
                                    "meaning": "Static location / destination vs Action location / 'from'",
                                    "conjugation": "Noun + 에 (있다/없다/가다/오다) · Noun + 에서 (action verbs)",
                                    "jp_cn": "JP: に (에) vs で・から (에서) · CN: 在(静态)/去 vs 在(动作)/从",
                                    "nuance": "Direct JP parallel: 집**에** 있어요 (家にいる) vs 카페**에서** 공부해요 (カフェで勉強する).",
                                    "examples": [
                                        {"ko": "도서관에 책이 많아요.", "romaja": "do-seo-gwa-ne chae-gi ma-na-yo.", "en": "There are many books in the library.", "jp_cn": "図書館 (도서관) = としょかん"},
                                        {"ko": "도서관에서 한국어를 공부해요.", "romaja": "do-seo-gwa-ne-seo han-gu-geo-reul gong-bu-hae-yo.", "en": "I study Korean at the library.", "jp_cn": "図書館で韓国語を勉強します"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Choose the right particle: 저는 학생___ 아니에요.", "options": ["은", "이", "를", "에"], "answer": 1, "explain": "아니다 always takes 이/가 (학생 ends in consonant → 학생이 아니에요)."},
                                {"q": "카페___ 친구를 만나요. (Meet a friend at a café)", "options": ["에", "에서", "을", "로"], "answer": 1, "explain": "만나다 is an action happening at a place → 에서 (like JP で)."},
                            ],
                        },
                        {
                            "id": "t1-w1-d2",
                            "day_label": "Day 2",
                            "title": "Negation (안 / 못) & Desires / Polite Requests",
                            "textbook_ref": "Sejong 1 Ch 5–8 · Vitamin 1 Ch 3",
                            "est_minutes": 15,
                            "summary": "Distinguish 'won't' (안) vs 'can't' (못), express wants, and ask politely.",
                            "grammar": [
                                {
                                    "id": "g-an-mot",
                                    "pattern": "안 / -지 않다 vs 못 / -지 못하다",
                                    "meaning": "Don't (choice/fact) vs Can't (inability/circumstance)",
                                    "conjugation": "안/못 + V (Note: N + 안/못 + 하다!) · Stem + -지 않다/못하다",
                                    "jp_cn": "JP: 〜ない (안) vs 〜できない (못) · CN: 不 vs 不能/没能",
                                    "nuance": "For 하다 verbs with a noun (공부하다, 운동하다), put 안/못 BEFORE 하다: 공부 안 해요, 운동 못 해요! (Never *안 공부해요).",
                                    "examples": [
                                        {"ko": "저는 결혼하지 않아요.", "romaja": "jeo-neun gyeol-ho-na-ji a-na-yo.", "en": "I don't plan to get married.", "jp_cn": "結婚しません (choice)"},
                                        {"ko": "배가 아파서 매운 음식을 못 먹어요.", "romaja": "bae-ga a-pa-seo mae-un eum-si-geul mon meo-geo-yo.", "en": "My stomach hurts so I can't eat spicy food.", "jp_cn": "食べられません (inability)"},
                                    ],
                                },
                                {
                                    "id": "g-gosipda",
                                    "pattern": "V-고 싶다",
                                    "meaning": "Want to V (1st & 2nd person only!)",
                                    "conjugation": "Verb stem + 고 싶다 → 고 싶어요",
                                    "jp_cn": "JP: 〜たい · CN: 想做…",
                                    "nuance": "Just like Japanese 〜たい vs 〜たがる: for 3rd person ('he/she wants to'), use V-고 싶어하다!",
                                    "examples": [
                                        {"ko": "서울에 여행 가고 싶어요.", "romaja": "seo-u-re yeo-haeng ga-go si-peo-yo.", "en": "I want to travel to Seoul.", "jp_cn": "ソウルへ旅行に行きたいです"},
                                        {"ko": "오늘은 집에서 쉬고 싶어요.", "romaja": "o-neu-reun ji-be-seo swi-go si-peo-yo.", "en": "Today I want to rest at home.", "jp_cn": "今日は家で休みたいです"},
                                    ],
                                },
                                {
                                    "id": "g-useyo-juseyo",
                                    "pattern": "V-(으)세요 & V-아/어 주세요",
                                    "meaning": "Please do (polite command) / Please do FOR me",
                                    "conjugation": "Consonant + 으세요 / Vowel or ㄹ-drop + 세요 · V-아/어 주세요",
                                    "jp_cn": "JP: 〜てください (세요) / 〜てくれますか (아/어 주세요) · CN: 请… / 请帮我…",
                                    "nuance": "Use -아/어 주세요 whenever the action benefits the speaker (e.g. 'please explain for me': 설명해 주세요).",
                                    "examples": [
                                        {"ko": "천천히 말해 주세요.", "romaja": "cheon-cheo-ni ma-rae ju-se-yo.", "en": "Please speak slowly (for me).", "jp_cn": "ゆっくり話してください"},
                                        {"ko": "여기에 앉으세요.", "romaja": "yeo-gi-e an-jeu-se-yo.", "en": "Please sit here.", "jp_cn": "ここに座ってください"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "How do you say 'I didn't study yesterday'?", "options": ["안 공부했어요", "공부 안 했어요", "공부 못 해요", "안 공부해요"], "answer": 1, "explain": "With N+하다 verbs, 안 goes right before 하다 → 공부 안 했어요."},
                                {"q": "Which fits: 'My friend wants to learn Korean'?", "options": ["친구가 한국어를 배우고 싶어요", "친구가 한국어를 배우고 싶어해요"], "answer": 1, "explain": "3rd person desire uses -고 싶어하다 (just like JP 〜たがっている)."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t1-w2",
                    "title": "Week 2 · Connectors, Time Clauses & Noun Modifiers",
                    "days": [
                        {
                            "id": "t1-w2-d1",
                            "day_label": "Day 3",
                            "title": "Linking Actions: -고, -아/어서, -(으)면서",
                            "textbook_ref": "Sejong 1 Ch 10–12 · Vitamin 1 Ch 5",
                            "est_minutes": 15,
                            "summary": "The 3 essential glue connectors for smooth, multi-clause sentences.",
                            "grammar": [
                                {
                                    "id": "g-go-aseo",
                                    "pattern": "V-고 vs A/V-아/어서",
                                    "meaning": "And / then (independent) vs Because / and then (tight sequence)",
                                    "conjugation": "Stem + 고 · Stem + 아/어서 (NO past tense -았/었 before -아/어서!)",
                                    "jp_cn": "JP: 〜て (고/아/어서) / 〜ので (아/어서) · CN: 和·然后 vs 因为·接着",
                                    "nuance": "CRITICAL RULE: Never attach -았/었- before -아/어서, and never use -아/어서 with imperatives (-세요) or suggestions (-읍시다)! Use -(으)니까 instead.",
                                    "examples": [
                                        {"ko": "친구를 만나서 밥을 먹었어요.", "romaja": "chin-gu-reul man-na-seo ba-beul meo-geo-sseo-yo.", "en": "I met my friend and ate (with them).", "jp_cn": "友達に会って(そのまま一緒に)食べた"},
                                        {"ko": "날씨가 추워서 코트를 입었어요.", "romaja": "nal-ssi-ga chu-wo-seo ko-teu-reul i-beo-sseo-yo.", "en": "Because it was cold, I wore a coat.", "jp_cn": "寒かったのでコートを着た"},
                                    ],
                                },
                                {
                                    "id": "g-myeonseo",
                                    "pattern": "V-(으)면서",
                                    "meaning": "While doing V1, (same subject) does V2",
                                    "conjugation": "Consonant + 으면서 / Vowel or ㄹ + 면서",
                                    "jp_cn": "JP: 〜ながら · CN: 一边…一边…",
                                    "nuance": "Both clauses MUST have the exact same subject!",
                                    "examples": [
                                        {"ko": "음악을 들으면서 산책해요.", "romaja": "eu-ma-geul deu-reu-myeon-seo san-chae-kae-yo.", "en": "I take a walk while listening to music.", "jp_cn": "音楽を聴きながら散歩します (散策)"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Which sentence is grammatically CORRECT?", "options": ["피곤했어서 일찍 잤어요.", "피곤해서 일찍 잤어요.", "피곤해서 일찍 자세요."], "answer": 1, "explain": "Never put past tense -았/었- before -아/어서, and don't pair -아/어서 with commands (-세요)."},
                            ],
                        },
                        {
                            "id": "t1-w2-d2",
                            "day_label": "Day 4",
                            "title": "Ability, Permission & Noun Modifiers (관형형)",
                            "textbook_ref": "Sejong 2 Ch 1–4 · Vitamin 1 Ch 6",
                            "est_minutes": 20,
                            "summary": "Turning verbs/adjectives into noun modifiers is the #1 key to reading Korean paragraphs fast!",
                            "grammar": [
                                {
                                    "id": "g-su-itda",
                                    "pattern": "V-(으)ㄹ 수 있다 / 없다 & -아/어도 되다 / -(으)면 안 되다",
                                    "meaning": "Can / cannot V · May I V / Must not V",
                                    "conjugation": "V-(으)ㄹ 수 있어요/없어요 · V-아/어도 돼요 · V-(으)면 안 돼요",
                                    "jp_cn": "JP: 〜ことができる / 〜てもいい / 〜てはいけない · CN: 能/不能 · 可以/不可以",
                                    "nuance": "Asking permission: 여기에서 사진을 찍어도 돼요? (May I take photos here?).",
                                    "examples": [
                                        {"ko": "한국 신문을 조금 읽을 수 있어요.", "romaja": "han-guk sin-mu-neul jo-geum il-geul su i-sseo-yo.", "en": "I can read Korean newspapers a little.", "jp_cn": "新聞 (신문) = しんぶん"},
                                        {"ko": "도서관에서 떠들면 안 돼요.", "romaja": "do-seo-gwa-ne-seo tteo-deul-myeon an dwae-yo.", "en": "You must not make noise in the library.", "jp_cn": "騒いではいけません"},
                                    ],
                                },
                                {
                                    "id": "g-modifiers",
                                    "pattern": "Noun Modifiers: A-(으)ㄴ N · V-는 N (pres) · V-(으)ㄴ N (past) · V-(으)ㄹ N (fut)",
                                    "meaning": "Adjective/Verb describing a Noun (the N that...)",
                                    "conjugation": "Adj: -(으)ㄴ · Verb Present: -는 · Verb Past: -(으)ㄴ · Verb Future: -(으)ㄹ",
                                    "jp_cn": "JP: 連体形 (食べる人 / 食べた人) · CN: …的 + 名词",
                                    "nuance": "Remember the 3-way Verb split: 먹는 음식 (food I eat), 먹은 음식 (food I ate), 먹을 음식 (food I will eat). Adjectives ONLY use -(으)ㄴ (예쁜 꽃, 좋은 책)!",
                                    "examples": [
                                        {"ko": "제가 어제 본 영화가 정말 재미있었어요.", "romaja": "je-ga eo-je bon yeong-hwa-ga jeong-mal jae-mi-i-sseo-sseo-yo.", "en": "The movie I watched yesterday was really fun.", "jp_cn": "昨日見た映画 (보다 → 본)"},
                                        {"ko": "주말에 만날 친구에게 연락했어요.", "romaja": "ju-ma-re man-nal chin-gu-e-ge yeol-la-kae-sseo-yo.", "en": "I contacted the friend I'll meet on the weekend.", "jp_cn": "週末に会う(予定の)友達 (만나다 → 만날)"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Translate 'the book I am reading now': 지금 ___ 책", "options": ["읽은", "읽는", "읽을"], "answer": 1, "explain": "Present-tense verb modifier always uses -는 → 읽는 책."},
                                {"q": "Translate 'delicious food' (맛있다 is special: takes -는!):", "options": ["맛있는 음식", "맛있은 음식", "맛있을 음식"], "answer": 0, "explain": "있다/없다 words (맛있다, 재미있다) ALWAYS take -는 as modifiers!"},
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "id": "topik2",
            "badge": "TOPIK 2",
            "title": "TOPIK 2 · Sejong 2–3 & Vitamin 2 Core",
            "textbooks": "Dream Sower / Sejong 2–3 · Vitamin Korean 2",
            "weeks": [
                {
                    "id": "t2-w1",
                    "title": "Week 1 · Intentions, Decisions & Trying Things",
                    "days": [
                        {
                            "id": "t2-w1-d1",
                            "day_label": "Day 1",
                            "title": "Plans & Decisions: -(으)려고 하다 vs -기로 하다",
                            "textbook_ref": "Sejong 2 Ch 11–13 · Vitamin 2 Ch 1",
                            "est_minutes": 18,
                            "summary": "Compare 'intend to' vs 'decided/promised to', plus 'try doing' and past experience.",
                            "grammar": [
                                {
                                    "id": "g-ryeogo-giro",
                                    "pattern": "V-(으)려고 하다 vs V-기로 하다",
                                    "meaning": "Intend to / plan to vs Decided to / agreed to",
                                    "conjugation": "V-(으)려고 해요 (intention) · V-기로 했어요 (decision already made!)",
                                    "jp_cn": "JP: 〜ようと思う vs 〜ことにする · CN: 打算做 vs 决定做",
                                    "nuance": "-기로 하다 is almost always used in the past tense (-기로 했어요 = 'decided to', just like JP 〜ことにした).",
                                    "examples": [
                                        {"ko": "올해 토픽 3급을 따려고 해요.", "romaja": "ol-hae to-pik sam-geu-beul tta-ryeo-go hae-yo.", "en": "I plan to get TOPIK Level 3 this year.", "jp_cn": "TOPIK3級を取ろうと思っています"},
                                        {"ko": "매일 한국어 짧은 글을 읽기로 했어요.", "romaja": "mae-il han-gu-geo jjal-beun geu-reul il-kki-ro hae-sseo-yo.", "en": "I decided to read a short Korean passage every day.", "jp_cn": "毎日短い文を読むことにしました"},
                                    ],
                                },
                                {
                                    "id": "g-boda-jeok",
                                    "pattern": "V-아/어 보다 & V-(으)ㄴ 적이 있다/없다",
                                    "meaning": "Try doing V / Have (never) experienced V",
                                    "conjugation": "V-아/어 봐요 · V-(으)ㄴ 적이 있어요/없어요",
                                    "jp_cn": "JP: 〜てみる / 〜たことがある · CN: 试着做 / 曾经做过",
                                    "nuance": "Combine them for 'have tried doing': 먹어 본 적이 있어요 (食べてみたことがある).",
                                    "examples": [
                                        {"ko": "이 옷을 한번 입어 봐도 돼요?", "romaja": "i o-seul han-beon i-beo bwa-do dwae-yo?", "en": "May I try on these clothes?", "jp_cn": "一度着てみてもいいですか"},
                                        {"ko": "제주도에 가 본 적이 없어요.", "romaja": "je-ju-do-e ga bon jeo-gi eop-sseo-yo.", "en": "I have never been to Jeju Island.", "jp_cn": "済州島に行ったことがありません"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "We decided to meet at 6 PM: 6시에 ___.", "options": ["만나기로 했어요", "만나려고 했어요", "만나 본 적이 있어요"], "answer": 0, "explain": "Mutual decision/agreement uses -기로 했어요 (〜ことにした)."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w2",
                    "title": "Week 2 · Conditions, Purpose & Background (-(으)ㄴ/는데)",
                    "days": [
                        {
                            "id": "t2-w2-d1",
                            "day_label": "Day 2",
                            "title": "Background -(으)ㄴ/는데, Purpose -기 위해서 & Reasons",
                            "textbook_ref": "Sejong 3 Ch 1–5 · Vitamin 2 Ch 3",
                            "est_minutes": 20,
                            "summary": "Master the single most versatile connector in spoken Korean: -(으)ㄴ/는데.",
                            "grammar": [
                                {
                                    "id": "g-neunde",
                                    "pattern": "A-(으)ㄴ데 / V-는데 / N-인데",
                                    "meaning": "Sets background context / soft 'but' / 'and so...'",
                                    "conjugation": "Verb + 는데 · Adj + (으)ㄴ데 · Noun + 인데 · Past + 았/었는데",
                                    "jp_cn": "JP: 〜んですが / 〜けれど · CN: …但是 / (铺垫背景)",
                                    "nuance": "Used constantly before asking a question, making a request, or contrasting two facts. Think Japanese 〜んですが!",
                                    "examples": [
                                        {"ko": "한국어를 배우고 있는데 읽기가 좀 어려워요.", "romaja": "han-gu-geo-reul bae-u-go in-neun-de il-kki-ga jom eo-ryeo-wo-yo.", "en": "I'm learning Korean, and/but reading is a bit tough.", "jp_cn": "韓国語を習っているんですが、読むのが少し難しいです"},
                                        {"ko": "지금 시간이 있는데 같이 커피 마실까요?", "romaja": "ji-geum si-ga-ni in-neun-de ga-chi keo-pi ma-sil-kka-yo?", "en": "I have time right now, so shall we grab coffee?", "jp_cn": "今時間があるんですが、一緒にコーヒー飲みましょうか"},
                                    ],
                                },
                                {
                                    "id": "g-giwihaeseo",
                                    "pattern": "V-기 위해서 / N-을/를 위해서",
                                    "meaning": "In order to V / For the sake of N",
                                    "conjugation": "Verb stem + 기 위해서 · Noun + 을/를 위해서",
                                    "jp_cn": "JP: 〜ために · CN: 为了…",
                                    "nuance": "Slightly more formal/emphatic than -(으)려고. Appears constantly in TOPIK reading passages.",
                                    "examples": [
                                        {"ko": "건강을 위해서 매일 운동해요.", "romaja": "geon-gang-eul wi-hae-seo mae-il un-dong-hae-yo.", "en": "I exercise every day for my health.", "jp_cn": "健康(건강)のために毎日運動します"},
                                        {"ko": "한국 친구와 이야기하기 위해서 공부해요.", "romaja": "han-guk chin-gu-wa i-ya-gi-ha-gi wi-hae-seo gong-bu-hae-yo.", "en": "I study in order to chat with Korean friends.", "jp_cn": "韓国の友達と話すために勉強します"},
                                    ],
                                },
                                {
                                    "id": "g-nikka-ttaemune",
                                    "pattern": "-(으)니까 vs -기 때문에",
                                    "meaning": "Because (subjective / pairs with commands) vs Because (clear objective cause)",
                                    "conjugation": "A/V-(으)니까 (OK with -세요/-읍시다!) · A/V-기 때문에 / N 때문에",
                                    "jp_cn": "JP: 〜から (니까) vs 〜せいで・〜ため (때문에) · CN: 因为(可接祈使) vs 因为(客观原因)",
                                    "nuance": "When giving advice/suggestions ('It's cold, so wear a coat!'), ALWAYS use -(으)니까, never -아/어서 or -기 때문에!",
                                    "examples": [
                                        {"ko": "비가 오니까 우산을 가져가세요.", "romaja": "bi-ga o-ni-kka u-sa-neul ga-jyeo-ga-se-yo.", "en": "Since it's raining, please take an umbrella.", "jp_cn": "雨が降っているから傘を持っていってください"},
                                        {"ko": "눈이 많이 왔기 때문에 길이 막혀요.", "romaja": "nu-ni ma-ni wat-kki ttae-mu-ne gi-ri ma-kyeo-yo.", "en": "Because it snowed heavily, the road is jammed.", "jp_cn": "雪がたくさん降ったため道が混んでいます"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Choose the natural sentence for giving advice: 'It's late, so take a taxi.'", "options": ["늦어서 택시를 타세요.", "늦으니까 택시를 타세요.", "늦기 때문에 택시를 타세요."], "answer": 1, "explain": "With commands (-세요) or suggestions (-ㄹ까요), use -(으)니까!"},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w3",
                    "title": "Week 3 · Halfway Sejong 3: Changes, Guesses & Sequences",
                    "is_current_week": True,
                    "days": [
                        {
                            "id": "t2-w3-d1",
                            "day_label": "Day 3 · YOU ARE HERE",
                            "title": "State Changes (-게 되다), Sequences (-고 나서) & Ongoing (-고 있다)",
                            "textbook_ref": "Sejong 3 Ch 6–8 (Dream Sower) · Vitamin 2 Ch 4",
                            "est_minutes": 20,
                            "is_current_day": True,
                            "summary": "Right at your Sejong 3 midpoint! These 3 patterns appear on almost every TOPIK reading page.",
                            "grammar": [
                                {
                                    "id": "g-gedoeda",
                                    "pattern": "V-게 되다",
                                    "meaning": "Come to / end up / turn out to V (change by circumstance)",
                                    "conjugation": "Verb stem + 게 되다 → 게 됐어요 (came to / ended up)",
                                    "jp_cn": "JP: 〜ようになる / 〜ことになる · CN: 变得… / 成为…",
                                    "nuance": "Exact twin of Japanese 〜ようになる & 〜ことになる! Emphasizes a shift in state or circumstance rather than pure willpower.",
                                    "examples": [
                                        {"ko": "한국 드라마를 자주 보면서 한국어에 관심이 생기게 됐어요.", "romaja": "han-guk deu-ra-ma-reul ja-ju bo-myeon-seo han-gu-geo-e gwan-si-mi saeng-gi-ge dwae-sseo-yo.", "en": "While watching K-dramas often, I came to get interested in Korean.", "jp_cn": "興味を持つようになりました"},
                                        {"ko": "다음 달에 서울로 출장을 가게 됐어요.", "romaja": "da-eum da-re seo-ul-lo chul-jang-eul ga-ge dwae-sseo-yo.", "en": "It turned out I'm going on a business trip to Seoul next month.", "jp_cn": "出張に行くことになりました (出張 = 출장)"},
                                    ],
                                },
                                {
                                    "id": "g-gonaseo",
                                    "pattern": "V-고 나서",
                                    "meaning": "After finishing V1, do V2",
                                    "conjugation": "Verb stem + 고 나서 (stronger 'after completion' than plain -고)",
                                    "jp_cn": "JP: 〜てから · CN: 做完…以后",
                                    "nuance": "Highlights that V1 is completely finished before V2 begins. Never used with adjectives.",
                                    "examples": [
                                        {"ko": "숙제를 다 하고 나서 게임을 했어요.", "romaja": "suk-jje-reul da ha-go na-seo ge-i-meul hae-sseo-yo.", "en": "After finishing all my homework, I played games.", "jp_cn": "宿題を全部してからゲームをした"},
                                        {"ko": "밥을 먹고 나서 커피를 마셔요.", "romaja": "ba-beul meok-kko na-seo keo-pi-reul ma-syeo-yo.", "en": "After eating, I drink coffee.", "jp_cn": "ご飯を食べてからコーヒーを飲みます"},
                                    ],
                                },
                                {
                                    "id": "g-goitda",
                                    "pattern": "V-고 있다",
                                    "meaning": "Be in the middle of V-ing / wearing (resultant state)",
                                    "conjugation": "Verb stem + 고 있어요 (Honorific: -고 계세요)",
                                    "jp_cn": "JP: 〜ている · CN: 正在做… / 穿着…",
                                    "nuance": "Just like Japanese 着ている, Korean 입고 있다 / 쓰고 있다 means 'currently wearing' (clothes/glasses/hat)!",
                                    "examples": [
                                        {"ko": "지금 세종 3권을 공부하고 있어요.", "romaja": "ji-geum se-jong sam-gwo-neul gong-bu-ha-go i-sseo-yo.", "en": "I am currently studying Sejong Book 3.", "jp_cn": "今セジョン3巻を勉強しています"},
                                        {"ko": "안경을 쓰고 있는 사람이 제 친구예요.", "romaja": "an-gyeong-eul sseu-go in-neun sa-ra-mi je chin-gu-ye-yo.", "en": "The person wearing glasses is my friend.", "jp_cn": "眼鏡をかけている人 (眼鏡 = 안경)"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Translate 'I ended up working in Tokyo (東京で働くことになった)': 도쿄에서 일하___.", "options": ["게 됐어요", "고 나서요", "기 위해서요"], "answer": 0, "explain": "-게 되다 matches Japanese 〜ことになる / 〜ようになる."},
                                {"q": "Translate 'After waking up, I drink water': 일어나___ 물을 마셔요.", "options": ["게 되고", "고 나서", "고 있어서"], "answer": 1, "explain": "-고 나서 = 〜てから (after completing V1)."},
                            ],
                        },
                        {
                            "id": "t2-w3-d2",
                            "day_label": "Day 4",
                            "title": "Guesses & Soft Questions: -것 같다, -나 보다, -(으)ㄹ 줄 알다",
                            "textbook_ref": "Sejong 3 Ch 8–10 · Vitamin 2 Ch 5",
                            "est_minutes": 20,
                            "summary": "Sound natural and polite by softening statements and questions (all featured in your grammar chart!).",
                            "grammar": [
                                {
                                    "id": "g-geotgatda",
                                    "pattern": "A-(으)ㄴ / V-는 / -(으)ㄹ 것 같다",
                                    "meaning": "It seems / looks like / I think (soft opinion or guess)",
                                    "conjugation": "Adj: -(으)ㄴ 것 같다 · Verb pres: -는 것 같다 · Past: -(으)ㄴ 것 같다 · Future/Guess: -(으)ㄹ 것 같다",
                                    "jp_cn": "JP: 〜みたいだ / 〜と思う · CN: 好像… / 似乎…",
                                    "nuance": "Koreans use -(으)ㄹ 것 같다 constantly to soften opinions ('I think it'll be good' = 좋을 것 같아요), just like Japanese いいと思います.",
                                    "examples": [
                                        {"ko": "내일은 비가 올 것 같아요.", "romaja": "nae-i-reun bi-ga ol kkeot ga-ta-yo.", "en": "It looks like it's going to rain tomorrow.", "jp_cn": "明日は雨が降りそうです"},
                                        {"ko": "이 식당 음식이 맛있는 것 같아요.", "romaja": "i sik-ttang eum-si-gi ma-sin-neun geot ga-ta-yo.", "en": "This restaurant's food seems delicious.", "jp_cn": "美味しいみたいです"},
                                    ],
                                },
                                {
                                    "id": "g-naboda",
                                    "pattern": "V-나 보다 / A-(으)ㄴ가 보다",
                                    "meaning": "Must be / seems like (inference from direct evidence!)",
                                    "conjugation": "Verb + 나 보다 · Adj + (으)ㄴ가 보다 · Past + 았/었나 보다",
                                    "jp_cn": "JP: 〜ようだ / 〜らしい (根拠あり) · CN: 看来… / 好像(有依据)",
                                    "nuance": "Stronger evidence-based guess than -것 같다 (e.g. seeing wet streets → 비가 왔나 봐요 = 'It must have rained!').",
                                    "examples": [
                                        {"ko": "길이 젖어 있어요. 밤에 비가 왔나 봐요.", "romaja": "gi-ri jeo-jeo i-sseo-yo. ba-me bi-ga wan-na bwa-yo.", "en": "The street is wet. It must have rained last night.", "jp_cn": "夜に雨が降ったみたいですね"},
                                        {"ko": "사람들이 줄을 길게 서 있어요. 정말 유명한가 봐요.", "romaja": "sa-ram-deu-ri ju-reul gil-ge seo i-sseo-yo. jeong-mal yu-myeong-han-ga bwa-yo.", "en": "People are lining up long. It must be really famous.", "jp_cn": "本当に有名みたいですね (有名 = 유명)"},
                                    ],
                                },
                                {
                                    "id": "g-jul-alda",
                                    "pattern": "V-(으)ㄹ 줄 알다 / 모르다 & -나요? / -(으)ㄴ가요?",
                                    "meaning": "Know how to V / Don't know how to V · Soft polite questions",
                                    "conjugation": "V-(으)ㄹ 줄 알아요/몰라요 · Verb/있다/없다 + 나요? · Adj + (으)ㄴ가요?",
                                    "jp_cn": "JP: 〜方を知っている / 〜でしょうか(柔らかな質問) · CN: 会做… / 委婉疑问",
                                    "nuance": "Watch the double meaning of -줄 알다: with -(으)ㄹ (운전할 줄 알아요) = 'know how to drive'; with past -(으)ㄴ/는 줄 알았어요 = 'I thought that...'!",
                                    "examples": [
                                        {"ko": "김치를 만들 줄 알아요?", "romaja": "gim-chi-reul man-deul jjul a-ra-yo?", "en": "Do you know how to make kimchi?", "jp_cn": "キムチの作り方を知っていますか"},
                                        {"ko": "여기가 좀 추운가요? 문 닫을까요?", "romaja": "yeo-gi-ga jom chu-un-ga-yo? mun da-deul-kka-yo?", "en": "Is it a bit cold in here? Shall I close the door?", "jp_cn": "少し寒いですか？ (soft question)"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "You see your friend yawning nonstop. Best evidence-based guess: 많이 피곤___.", "options": ["한가 봐요", "할 줄 알아요", "하나요"], "answer": 0, "explain": "피곤하다 is an adjective → -(으)ㄴ가 보다 (피곤한가 봐요 = must be tired)."},
                                {"q": "Soft polite question with 있다: 혹시 시간 ___?", "options": ["있은가요?", "있나요?", "있는가요?"], "answer": 1, "explain": "있다/없다 naturally take -나요? → 시간 있나요?"},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w4",
                    "title": "Week 4 · Conversational Nuance & Indirect Quotation (-대요)",
                    "days": [
                        {
                            "id": "t2-w4-d1",
                            "day_label": "Day 5",
                            "title": "Conversational Endings: -거든요, -네요, -는걸요, -곤 하다",
                            "textbook_ref": "Sejong 3 Ch 11–13 · Vitamin 2 Ch 6",
                            "est_minutes": 20,
                            "summary": "The exact natural endings natives use in every conversation (all on your grammar sheet!).",
                            "grammar": [
                                {
                                    "id": "g-geodeunyo",
                                    "pattern": "A/V-거든요 & A/V-네요 & A/V-는걸요",
                                    "meaning": "Giving a reason listener doesn't know / Expressing surprise / Mildly countering or exclaiming",
                                    "conjugation": "Stem + 거든요 · Stem + 네요 · Verb + 는걸요 / Adj + (으)ㄴ걸요",
                                    "jp_cn": "JP: 〜んですよ (거든요) / 〜ですね!(네요) / 〜ものですよ(는걸요) · CN: 因为…嘛 / 真…呀 / 其实…呢",
                                    "nuance": "-거든요 = 'You see, it's because...' (info new to listener). -네요 = immediate reaction ('Oh, it's so warm today!'). -는걸요 = gentle surprise or polite disagreement ('Actually, it's quite easy!').",
                                    "examples": [
                                        {"ko": "내일 시험이 있거든요. 그래서 못 가요.", "romaja": "nae-il si-heo-mi it-kkeo-deu-nyo. geu-rae-seo mot kka-yo.", "en": "You see, I have an exam tomorrow. So I can't go.", "jp_cn": "明日試験があるんですよ (試験 = 시험)"},
                                        {"ko": "한국어를 정말 잘하시네요!", "romaja": "han-gu-geo-reul jeong-mal ja-ra-si-ne-yo!", "en": "Wow, you speak Korean really well!", "jp_cn": "韓国語がとてもお上手ですね！"},
                                        {"ko": "생각보다 어렵지 않은걸요.", "romaja": "saeng-gak-ppo-da eo-ryeop-jji a-neun-geol-lyo.", "en": "Actually, it's not as hard as I thought!", "jp_cn": "思ったより難しくないですよ"},
                                    ],
                                },
                                {
                                    "id": "g-gonhada-gidohada",
                                    "pattern": "V-곤 하다 · V-기도 하다 · V-는 길이다",
                                    "meaning": "Used to / often do · Also sometimes do · Be on the way to",
                                    "conjugation": "V-곤 해요/했어요 · V-기도 해요 · V-는 길이에요",
                                    "jp_cn": "JP: よく〜したものだ / 〜することもある / 〜途中だ · CN: 常常… / 也做… / 去…的路上",
                                    "nuance": "All 3 are high-frequency Sejong 3 / TOPIK 2 expressions.",
                                    "examples": [
                                        {"ko": "스트레스를 받으면 매운 음식을 먹곤 해요.", "romaja": "seu-teu-re-seu-reul ba-deu-myeon mae-un eum-si-geul meok-kkon hae-yo.", "en": "When I'm stressed, I often eat spicy food.", "jp_cn": "よく辛いものを食べます"},
                                        {"ko": "지금 집에 가는 길이에요.", "romaja": "ji-geum ji-be ga-neun gi-ri-e-yo.", "en": "I'm on my way home right now.", "jp_cn": "今家に帰る途中です"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Your friend asks why you're studying late. You explain (new info): 내일 발표가 있___.", "options": ["거든요", "네요", "곤 해요"], "answer": 0, "explain": "-거든요 gives a background reason the listener didn't know (〜んですよ)."},
                            ],
                        },
                        {
                            "id": "t2-w4-d2",
                            "day_label": "Day 6",
                            "title": "Indirect Quotation & Hearsay: -다고/-대요, -래요, -냬요, -재요",
                            "textbook_ref": "Sejong 3 Ch 13–14 · Vitamin 2 Ch 7",
                            "est_minutes": 20,
                            "summary": "The big boss of Sejong 3! Once you see the 4-way pattern, it clicks immediately.",
                            "grammar": [
                                {
                                    "id": "g-indirect-quote",
                                    "pattern": "Statement -ㄴ/는대요 · Adj -대요 · Noun -(이)래요 · Question -냬요 · Command -(으)래요 · Suggestion -재요",
                                    "meaning": "I heard that... / (Someone) said that...",
                                    "conjugation": "Short form of -다고 해요 → -대요 · -라고 해요 → -래요 · -냐고 해요 → -냬요 · -자고 해요 → -재요",
                                    "jp_cn": "JP: 〜そうだ / 〜と言っていた (伝聞・間接話法) · CN: 听说… / 说…(间接引语)",
                                    "nuance": "Remember the 4 vowels: 다→대 (statement), 라→래 (noun/command), 냐→냬 (question), 자→재 (let's)! Also notice formal -답니다 (written/storytelling) and -데요 (recounting what you personally saw/experienced).",
                                    "examples": [
                                        {"ko": "내일 눈이 온대요.", "romaja": "nae-il nu-ni on-dae-yo.", "en": "I heard it's going to snow tomorrow.", "jp_cn": "明日雪が降るそうです (오다 → 온대요)"},
                                        {"ko": "이 카페 커피가 맛있대요.", "romaja": "i ka-pe keo-pi-ga ma-sit-ttae-yo.", "en": "They say this café's coffee is delicious.", "jp_cn": "美味しいそうです (Adj → -대요)"},
                                        {"ko": "친구가 같이 영화 보재요.", "romaja": "chin-gu-ga ga-chi yeong-hwa bo-jae-yo.", "en": "My friend says let's watch a movie together.", "jp_cn": "一緒に映画を見ようって (자고 해요 → 재요)"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Report a statement (Action verb 가다): 민수가 한국에 ___.", "options": ["가대요", "간대요", "가재요"], "answer": 1, "explain": "Present-tense action verbs take -ㄴ/는대요 → 간대요."},
                                {"q": "Report a suggestion ('Let's eat together'): 친구가 같이 밥 ___.", "options": ["먹대요", "먹래요", "먹재요"], "answer": 2, "explain": "Suggestions (-자고 해요) contract to -재요 → 먹재요!"},
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "id": "topik34",
            "badge": "TOPIK 3–4",
            "title": "TOPIK 3–4 · Intermediate Bridge",
            "textbooks": "Sejong 4 · Vitamin Korean 3",
            "weeks": [
                {
                    "id": "t3-w1",
                    "title": "Week 1 · Negative Causes, Habits & Conditions",
                    "days": [
                        {
                            "id": "t3-w1-d1",
                            "day_label": "Day 1",
                            "title": "Negative Causes: -느라고 vs -는 바람에 & -다 보면",
                            "textbook_ref": "Sejong 4 Ch 1–3 · Vitamin 3 Ch 1",
                            "est_minutes": 25,
                            "summary": "High-frequency TOPIK II grammar for explaining excuses, unexpected causes, and gradual outcomes.",
                            "grammar": [
                                {
                                    "id": "g-neurago-barame",
                                    "pattern": "V-느라고 vs V-는 바람에",
                                    "meaning": "Because I was busy doing V (same subj, neg result) vs Because V unexpectedly happened (neg result)",
                                    "conjugation": "V-느라고 (same subject only!) · V-는 바람에 (any subject, past tense result)",
                                    "jp_cn": "JP: 〜するのに(忙しくて) vs 〜したせいで(急に) · CN: 因为忙着做… / 因为(意外)…导致",
                                    "nuance": "Both end in a NEGATIVE result! Key difference: -느라고 = intentional action by same subject ('busy studying so I couldn't sleep'); -는 바람에 = sudden/unexpected event ('bus broke down so I was late').",
                                    "examples": [
                                        {"ko": "시험 공부를 하느라고 잠을 못 잤어요.", "romaja": "si-heom gong-bu-reul ha-neu-ra-go ja-meul mot jja-sseo-yo.", "en": "I was so busy studying for the exam that I couldn't sleep.", "jp_cn": "試験勉強をしていて寝られなかった"},
                                        {"ko": "갑자기 비가 오는 바람에 옷이 다 젖었어요.", "romaja": "gap-jja-gi bi-ga o-neun ba-ra-me o-si da jeo-jeo-sseo-yo.", "en": "Because it suddenly rained, my clothes got completely soaked.", "jp_cn": "急に雨が降ったせいで全部濡れた"},
                                    ],
                                },
                                {
                                    "id": "g-dabomyeon",
                                    "pattern": "V-다 보면",
                                    "meaning": "If you keep doing V, eventually you'll find/become...",
                                    "conjugation": "Verb stem + 다 보면 (often paired with -게 되다 or -(으)ㄹ 거예요)",
                                    "jp_cn": "JP: 〜し続けていると / 〜しているうちに · CN: 如果继续做…的话(自然就会…)",
                                    "nuance": "Encouraging, natural pattern for habits and language learning!",
                                    "examples": [
                                        {"ko": "매일 조금씩 읽다 보면 읽기 속도가 빨라질 거예요.", "romaja": "mae-il jo-geum-ssik ik-tta bo-myeon il-kki sok-tto-ga ppal-la-jil kkeo-ye-yo.", "en": "If you keep reading a little every day, your reading speed will get faster.", "jp_cn": "毎日少しずつ読んでいるうちに速くなりますよ"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Choose the right connector (different subjects, sudden event): 지하철이 고장 나___ 지각했어요.", "options": ["느라고", "는 바람에", "다 보면"], "answer": 1, "explain": "Subway breaking down is an unexpected event with a different subject → -는 바람에!"},
                            ],
                        },
                        {
                            "id": "t3-w1-d2",
                            "day_label": "Day 2",
                            "title": "High-Yield Nuances: -기만 하면 되다, -는 척하다, -다시피, -다니, -나 마나",
                            "textbook_ref": "Sejong 4 Ch 4–7 · Vitamin 3 Ch 3",
                            "est_minutes": 25,
                            "summary": "Completes every single pattern from your Xiaohongshu grammar chart with crisp JP/CN hooks.",
                            "grammar": [
                                {
                                    "id": "g-giman-cheok",
                                    "pattern": "V-기만 하면 되다 · A/V-는 척하다 · V-고자 하다",
                                    "meaning": "All you need to do is V · Pretend to V · Intend/wish to V (formal)",
                                    "conjugation": "V-기만 하면 돼요 · V-는/(으)ㄴ 척해요 · V-고자 합니다",
                                    "jp_cn": "JP: 〜さえすればいい / 〜ふりをする / 〜ようとする · CN: 只要做…就可以 / 装作… / 打算做…(书面)",
                                    "nuance": "-고자 하다 is the formal/essay cousin of -(으)려고 하다 — great for TOPIK II writing!",
                                    "examples": [
                                        {"ko": "여기에 이름만 쓰기만 하면 돼요.", "romaja": "yeo-gi-e i-reum-man sseu-gi-man ha-myeon dwae-yo.", "en": "All you have to do is write your name here.", "jp_cn": "名前を書くだけでいいです"},
                                        {"ko": "모르는데 아는 척했어요.", "romaja": "mo-reu-neun-de a-neun cheo-kae-sseo-yo.", "en": "I didn't know, yet I pretended to know.", "jp_cn": "知らないのに知っているふりをした"},
                                    ],
                                },
                                {
                                    "id": "g-dasipi-dani-namana",
                                    "pattern": "V-다시피 · A/V-다니 · V-나 마나 · V-듯이 · 될 수 있는 대로 / -ㄴ 한",
                                    "meaning": "As you know/see · Surprise ('To think that...!') · Pointless whether or not · As if · As much as possible",
                                    "conjugation": "알다시피/보시다시피 · -다니(요)! · V-나 마나 · V-듯이 · 가능한 한 / 될 수 있는 대로",
                                    "jp_cn": "JP: ご存じの通り / 〜なんて! / 〜ても無駄 / 〜のように / できるだけ · CN: 正如… / 居然… / 不管是否都 / 像…一样 / 尽可能",
                                    "nuance": "Pair these with V-기를 바라다 ('hope that...', formal) and you've covered 100% of the chart!",
                                    "examples": [
                                        {"ko": "아시다시피 다음 주는 휴가입니다.", "romaja": "a-si-da-si-pi da-eum ju-neun hyu-ga-im-ni-da.", "en": "As you know, next week is vacation.", "jp_cn": "ご存じの通り来週は休暇(휴가)です"},
                                        {"ko": "벌써 한국어를 그렇게 잘하다니 놀랐어요!", "romaja": "beol-sseo han-gu-geo-reul geu-reo-ke ja-ra-da-ni nol-la-sseo-yo!", "en": "I'm amazed that you already speak Korean so well!", "jp_cn": "もうそんなに上手だなんて驚いた！"},
                                        {"ko": "지금 출발해도 늦었으니까 가나 마나예요.", "romaja": "ji-geum chul-ba-rae-do neu-jeo-sseu-ni-kka ga-na ma-na-ye-yo.", "en": "Even if we leave now it's late, so there's no point going.", "jp_cn": "行っても行かなくても同じ(無駄)だ"},
                                    ],
                                },
                            ],
                            "quiz": [
                                {"q": "Translate 'As you can see' (보다): 보시___", "options": ["다시피", "나 마나", "는 척해요"], "answer": 0, "explain": "보시다시피 = as you can see (ご覧の通り)."},
                                {"q": "Translate 'He pretended to sleep': 자___ 했어요.", "options": ["는 척", "나 마나", "기만 하면"], "answer": 0, "explain": "자다 + -는 척하다 → 자는 척했어요 (寝たふりをした)."},
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
