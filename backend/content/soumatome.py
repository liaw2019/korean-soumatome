from __future__ import annotations


def _g(
    gid: str,
    pattern: str,
    category: str,
    meaning: str,
    conjugation: str,
    jp_cn: str,
    nuance: str,
    examples: list[tuple[str, str, str, str]],
) -> dict:
    return {
        "id": gid,
        "pattern": pattern,
        "category": category,
        "meaning": meaning,
        "conjugation": conjugation,
        "jp_cn": jp_cn,
        "nuance": nuance,
        "examples": [
            {"ko": ko, "romaja": rom, "en": en, "jp_cn": jc}
            for ko, rom, en, jc in examples
        ],
    }


SOUMATOME_DATA = {
    "pacing_guide": {
        "title": "TOPIK 1–6 Grammar Studio (Soumatome × Shin Kanzen Master)",
        "subtitle": "160+ essential Korean grammar patterns across TOPIK 1 to TOPIK 6, organized by level and function category with EN / 日本語 / 中文 bridges.",
        "current_beacon": {
            "day_id": "t2-w3-d1",
            "label": "Halfway Sejong 3 (TOPIK 2 · W3)",
            "advice": "Browse by TOPIK 1–6 level and filter by function category (Particles, Cause, Contrast, Quotes, Rhetoric), or follow the daily pacing spreads.",
        },
        "tracks": [
            {
                "id": "topik1",
                "badge": "TOPIK 1",
                "title": "TOPIK 1 · Core Foundations",
                "textbooks": "Sejong 1–2 · Vitamin 1",
                "pace": "2 Weeks · ~15 min/day",
                "vocab_target": "~800 words",
                "goal": "All core particles (은/는, 이/가, 에/에서, 밖에, 마다), tenses, negation, connectors, and noun modifiers.",
            },
            {
                "id": "topik2",
                "badge": "TOPIK 2",
                "title": "TOPIK 2 · Elementary-Intermediate",
                "textbooks": "Dream Sower / Sejong 2–3 · Vitamin 2",
                "pace": "4 Weeks · ~20 min/day",
                "vocab_target": "~1,800 words",
                "goal": "Intentions, auxiliaries (-아/어 놓다/버리다), state changes, soft endings (-거든요/-잖아요), and indirect quotations.",
            },
            {
                "id": "topik3",
                "badge": "TOPIK 3",
                "title": "TOPIK 3 · Lower Intermediate",
                "textbooks": "Sejong 4 · Vitamin 3",
                "pace": "3 Weeks · ~20 min/day",
                "vocab_target": "~3,000 words",
                "goal": "Negative causes (-느라고/-는 바람에), concessions (-는데도/-반면에), conditions (-수록/-다 보면), and nuances.",
            },
            {
                "id": "topik4",
                "badge": "TOPIK 4",
                "title": "TOPIK 4 · Upper Intermediate",
                "textbooks": "Sejong 5–6 · Vitamin 4",
                "pace": "4 Weeks · ~25 min/day",
                "vocab_target": "~4,500 words",
                "goal": "News/essay patterns: -자마자, -채로, -(으)ㄹ까 봐, -더니, -는 김에, -아/어 봤자, -기 일쑤이다, -는 법이다.",
            },
            {
                "id": "topik56",
                "badge": "TOPIK 5–6",
                "title": "TOPIK 5–6 · Advanced & Rhetoric",
                "textbooks": "Sejong 7–8 · TOPIK II High-Score",
                "pace": "6 Weeks · ~30 min/day",
                "vocab_target": "~6,500+ words",
                "goal": "Formal essays & editorials: -(으)ㅁ에 따라, -(으)로 인하여, -(으)ㄹ지언정, -느니 차라리, -기 짝이 없다, -(으)ㄹ 따름이다.",
            },
        ],
    },
    "levels": [
        # =========================================================
        # TOPIK 1 — 40 DISTINCT GRAMMAR POINTS
        # =========================================================
        {
            "id": "topik1",
            "badge": "TOPIK 1",
            "title": "TOPIK 1 · Core Foundations (40 Points)",
            "textbooks": "Sejong 1–2 · Vitamin Korean 1",
            "weeks": [
                {
                    "id": "t1-w1",
                    "title": "Week 1 · Particles, Copula, Tenses & Negation",
                    "days": [
                        {
                            "id": "t1-w1-d1",
                            "day_label": "Day 1",
                            "title": "Copula & Core Sentence Particles",
                            "textbook_ref": "Sejong 1 Ch 1–3 · Vitamin 1 Ch 1",
                            "est_minutes": 15,
                            "summary": "The fundamental particle backbone — almost a 1:1 mirror of Japanese は / が / を / の.",
                            "grammar": [
                                _g("g-ieyo", "N-이에요 / 예요", "Copula", "To be N", "Consonant + 이에요 / Vowel + 예요", "JP: 〜です · CN: 是", "Polite copula. Formal equivalent is -입니다.", [("저는 회사원이에요.", "jeo-neun hoe-sa-won-i-e-yo.", "I am an office worker.", "会社員です")]),
                                _g("g-anida", "N-이/가 아니다", "Copula", "To NOT be N", "N + 이/가 아니에요", "JP: 〜ではありません · CN: 不是", "Always requires subject particle 이/가 before 아니다.", [("이것은 커피가 아니에요.", "i-geo-seun keo-pi-ga a-ni-e-yo.", "This is not coffee.", "コーヒーではありません")]),
                                _g("g-eunneun", "N-은/는", "Particles", "Topic / Contrast marker", "Consonant + 은 / Vowel + 는", "JP: 〜は · CN: (话题/对比)", "Marks known topics, general facts, or contrast ('A is…, but B is…').", [("일본어는 쉬운데 한국어는 어려워요.", "il-bo-neo-neun swi-un-de han-gu-geo-neun eo-ryeo-wo-yo.", "Japanese is easy, but Korean is hard.", "日本語は…韓国語は…")]),
                                _g("g-iga", "N-이/가", "Particles", "Subject / New-info marker", "Consonant + 이 / Vowel + 가", "JP: 〜が · CN: (主语/新信息)", "Marks new information, answers 'who/what?', and pairs with 있다/없다/아니다.", [("비가 와요.", "bi-ga wa-yo.", "It is raining.", "雨が降っています")]),
                                _g("g-eulreul", "N-을/를", "Particles", "Direct object marker", "Consonant + 을 / Vowel + 를", "JP: 〜を · CN: (宾语)", "Marks the target of an action verb; often omitted in casual speech.", [("매일 한국어를 공부해요.", "mae-il han-gu-geo-reul gong-bu-hae-yo.", "I study Korean every day.", "韓国語を勉強します")]),
                                _g("g-ui", "N1-의 N2", "Particles", "Possessive ('s / of)", "N1 + 의 (pronounced [에] in speech!)", "JP: 〜の · CN: …的", "Spoken as [e], and often omitted (제 가방, 친구 집).", [("이것은 제 친구의 책이에요.", "i-geo-seun je chin-gu-e chae-gi-e-yo.", "This is my friend's book.", "友達の本です")]),
                            ],
                            "quiz": [
                                {"q": "저는 학생___ 아니에요.", "options": ["은", "이", "를"], "answer": 1, "explain": "아니다 always takes 이/가 → 학생이 아니에요."},
                            ],
                        },
                        {
                            "id": "t1-w1-d2",
                            "day_label": "Day 2",
                            "title": "Location, Direction & Companion Particles",
                            "textbook_ref": "Sejong 1 Ch 4–6 · Vitamin 1 Ch 2",
                            "est_minutes": 15,
                            "summary": "Master every place, time, recipient, and instrumental particle.",
                            "grammar": [
                                _g("g-e", "N-에", "Particles", "At/in (static), to (destination), at (time)", "Place/Time + 에", "JP: 〜に · CN: 在(静态)/去/在(时间)", "Pairs with 있다/없다/가다/오다/살다 and specific times (7시에). Never used with 오늘/어제/내일.", [("도서관에 책이 많아요.", "do-seo-gwa-ne chae-gi ma-na-yo.", "There are many books in the library.", "図書館に本が多いです")]),
                                _g("g-eseo", "N-에서", "Particles", "At/in (action) · From (place)", "Place + 에서", "JP: 〜で / 〜から · CN: 在(动作)/从", "Where an action takes place, or starting point of movement.", [("카페에서 공부해요.", "ka-pe-e-seo gong-bu-hae-yo.", "I study at a café.", "カフェで勉強します")]),
                                _g("g-ege", "N-에게 / 한테 / 께", "Particles", "To (a person/animal)", "에게 (written/polite) · 한테 (spoken) · 께 (honorific)", "JP: 〜に (人) · CN: 给…/向…", "Reverse ('from a person') is 에게서 / 한테서.", [("친구한테 선물을 줬어요.", "chin-gu-han-te seon-mu-reul jwo-sseo-yo.", "I gave a gift to my friend.", "友達にプレゼントをあげた")]),
                                _g("g-wagwa", "N-와/과 · (이)랑 · 하고", "Particles", "And / With", "와/과 (formal) · (이)랑 (casual) · 하고 (neutral)", "JP: 〜と · CN: 和/跟", "Connects nouns or means 'together with'.", [("빵하고 우유를 샀어요.", "ppang-ha-go u-yu-reul sa-sseo-yo.", "I bought bread and milk.", "パンと牛乳を買った")]),
                                _g("g-euro", "N-(으)로", "Particles", "By means of / Toward / Made of / As", "Consonant + 으로 / Vowel or ㄹ + 로", "JP: 〜で (手段) / 〜へ (方向) · CN: 用/乘/朝…", "One of the most versatile particles: 버스로 (by bus), 한국어로 (in Korean), 오른쪽으로 (to the right).", [("지하철로 20분 걸려요.", "ji-ha-cheol-lo i-sip-ppun geol-lyeo-yo.", "It takes 20 minutes by subway.", "地下鉄で20分かかります")]),
                                _g("g-buteo-kkaji", "N1-부터 N2-까지", "Particles", "From N1 to/until N2 (time/range)", "Time/order + 부터 … 까지 (Places prefer 에서…까지)", "JP: 〜から〜まで · CN: 从…到…", "부터 is mainly for time/sequence; 에서 is mainly for physical places.", [("아침 9시부터 6시까지 일해요.", "a-chim a-hop-ssi-bu-teo yeo-seot-ssi-kka-ji i-rae-yo.", "I work from 9 AM to 6 PM.", "9時から6時まで働きます")]),
                            ],
                            "quiz": [
                                {"q": "카페___ 친구를 만나요.", "options": ["에", "에서", "로"], "answer": 1, "explain": "만나다 is an action occurring at a place → 에서 (JP で)."},
                            ],
                        },
                        {
                            "id": "t1-w1-d3",
                            "day_label": "Day 3",
                            "title": "Special Scope Particles (도, 만, 밖에, 마다, 보다, 처럼)",
                            "textbook_ref": "Sejong 1–2 · Vitamin 1 Ch 4",
                            "est_minutes": 18,
                            "summary": "The high-frequency scope particles that mirror Japanese も, だけ, しか, ごとに, より, みたいに.",
                            "grammar": [
                                _g("g-do", "N-도", "Particles", "Also / Too / Even", "Replaces 은/는, 이/가, 을/를; stacks after 에/에서 (에도)", "JP: 〜も · CN: 也/连…都", "Never say *은도 or *을도 — 도 replaces subject/object markers directly.", [("저도 한국 음식을 좋아해요.", "jeo-do han-guk eum-si-geul jo-a-hae-yo.", "I also like Korean food.", "私も韓国料理が好きです")]),
                                _g("g-man", "N-만", "Particles", "Only / Just", "Noun + 만 (replaces 은/는, 이/가, 을/를)", "JP: 〜だけ · CN: 只/仅仅", "Neutral 'only' (unlike 밖에, works with positive verbs).", [("커피만 마셨어요.", "keo-pi-man ma-syeo-sseo-yo.", "I only drank coffee.", "コーヒーだけ飲みました")]),
                                _g("g-bakke", "N-밖에 (+ Negative)", "Particles", "Nothing but / Only (feels insufficient)", "N + 밖에 + 없다 / 안 V / 못 V", "JP: 〜しか〜ない · CN: 只有…(嫌少)", "EXACT match to Japanese 〜しか〜ない! Always requires a negative verb.", [("지갑에 천 원밖에 없어요.", "ji-ga-be cheon won-ba-kke eop-sseo-yo.", "I only have 1,000 won in my wallet.", "財布に千ウォンしかない")]),
                                _g("g-mada", "N-마다", "Particles", "Every / Each", "Noun + 마다 (날마다, 주말마다, 사람마다)", "JP: 〜ごとに / 毎〜 · CN: 每…", "Expresses repetition or variation per unit.", [("주말마다 등산을 가요.", "ju-mal-ma-da deung-sa-neul ga-yo.", "I go hiking every weekend.", "週末ごとに登山に行きます")]),
                                _g("g-boda", "N-보다 (더)", "Particles", "More than N", "A는/이 B보다 (더) Adj/V", "JP: 〜より(もっと) · CN: 比…(更)", "Pair with 제일/가장 for superlatives ('the most').", [("어제보다 오늘이 더 따뜻해요.", "eo-je-bo-da o-neu-ri deo tta-tteu-tae-yo.", "Today is warmer than yesterday.", "昨日より今日の方が暖かいです")]),
                                _g("g-cheoreom", "N-처럼 / N-같이", "Particles", "Like / As if N", "Noun + 처럼 (no space!)", "JP: 〜のように / 〜みたいに · CN: 像…一样", "With nouns, 처럼 and 같이 are interchangeable.", [("한국 사람처럼 발음이 좋아요.", "han-guk sa-ram-cheo-reom ba-reu-mi jo-a-yo.", "Your pronunciation is good like a Korean native.", "韓国人のように発音が良いです")]),
                            ],
                            "quiz": [
                                {"q": "시간이 5분___ 없어요. (Like JP 5分しかない)", "options": ["만", "밖에", "마다"], "answer": 1, "explain": "밖에 pairs with negative 없다/안/못 → 5분밖에 없어요."},
                            ],
                        },
                        {
                            "id": "t1-w1-d4",
                            "day_label": "Day 4",
                            "title": "Tenses, Negation & Honorifics",
                            "textbook_ref": "Sejong 1 Ch 5–8 · Vitamin 1 Ch 3",
                            "est_minutes": 18,
                            "summary": "Present, past, future, 'won't vs can't', and subject honorific -(으)시-.",
                            "grammar": [
                                _g("g-aoyo", "A/V-아/어요", "Tenses", "Polite present tense", "ㅏ/ㅗ → 아요 · other → 어요 · 하다 → 해요", "JP: 〜ます / 〜です · CN: (现在时敬语)", "Default everyday polite ending.", [("매일 아침 커피를 마셔요.", "mae-il a-chim keo-pi-reul ma-syeo-yo.", "I drink coffee every morning.", "毎朝コーヒーを飲みます")]),
                                _g("g-asseoyo", "A/V-았/었어요", "Tenses", "Past tense", "ㅏ/ㅗ → 았어요 · other → 었어요 · 하다 → 했어요", "JP: 〜ました / 〜た · CN: …了(过去)", "Double past (-았/었었어요) means a past state that is no longer true.", [("어제 친구와 영화를 봤어요.", "eo-je chin-gu-wa yeong-hwa-reul bwa-sseo-yo.", "Yesterday I watched a movie with a friend.", "昨日映画を見ました")]),
                                _g("g-geoyeyo", "V-(으)ㄹ 거예요", "Tenses", "Future plan ('will') / Supposition", "Consonant + 을 거예요 / Vowel or ㄹ + ㄹ 거예요", "JP: 〜つもりだ / 〜でしょう · CN: 打算… / 将会…", "With 1st person = intention; with 3rd person/weather = guess.", [("내일 도서관에 갈 거예요.", "nae-il do-seo-gwa-ne gal kkeo-ye-yo.", "I will go to the library tomorrow.", "明日図書館に行きます")]),
                                _g("g-an", "안 A/V & A/V-지 않다", "Negation", "Do not / Is not (choice or fact)", "안 + V (N 안 하다!) · Stem + 지 않아요", "JP: 〜ない · CN: 不…", "For N+하다 verbs, put 안 BEFORE 하다: 공부 안 해요!", [("저는 결혼하지 않아요.", "jeo-neun gyeol-ho-na-ji a-na-yo.", "I am not getting married.", "結婚しません")]),
                                _g("g-mot", "못 V & V-지 못하다", "Negation", "Cannot V (inability / external block)", "못 + V (N 못 하다!) · Stem + 지 못해요", "JP: 〜できない · CN: 不能 / 没能", "Used only with action verbs (not adjectives).", [("배가 아파서 못 먹어요.", "bae-ga a-pa-seo mon meo-geo-yo.", "My stomach hurts so I can't eat.", "食べられません")]),
                                _g("g-eusi", "A/V-(으)시-", "Honorifics", "Subject honorific (elevating the subject)", "Consonant + 으세요 / Vowel or ㄹ-drop + 세요 (past: -(으)셨어요)", "JP: お〜になる / 〜られる (尊敬語) · CN: (主体敬语)", "Special stems: 먹다→드시다, 자다→주무시다, 있다→계시다.", [("선생님께서 한국어를 가르치세요.", "seon-saeng-nim-kke-seo han-gu-geo-reul ga-reu-chi-se-yo.", "The teacher teaches Korean.", "先生が教えていらっしゃいます")]),
                            ],
                            "quiz": [
                                {"q": "Choose the correct negation of 운동하다:", "options": ["안 운동해요", "운동 안 해요", "운동 못 있어요"], "answer": 1, "explain": "With N+하다 verbs, 안/못 goes directly before 하다 → 운동 안 해요."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t1-w2",
                    "title": "Week 2 · Connectors, Modality, Time & Modifiers",
                    "days": [
                        {
                            "id": "t1-w2-d1",
                            "day_label": "Day 5",
                            "title": "Core Clause Connectors (-고, -아/어서, -지만, -(으)면, -(으)니까, -(으)면서)",
                            "textbook_ref": "Sejong 1 Ch 10–14 · Vitamin 1 Ch 5",
                            "est_minutes": 20,
                            "summary": "The 6 workhorse connectors that join 80% of everyday Korean sentences.",
                            "grammar": [
                                _g("g-go", "A/V-고", "Connectors", "And / And then", "Stem + 고", "JP: 〜て / 〜し · CN: 和 / 然后", "Lists states or sequential actions without tight cause-effect.", [("밥을 먹고 학교에 가요.", "ba-beul meok-kko hak-kkyo-e ga-yo.", "I eat and go to school.", "ご飯を食べて学校に行きます")]),
                                _g("g-aseo", "A/V-아/어서", "Cause", "Because / And then (tight sequence)", "Stem + 아/어서 (NO past -았/었 before it!)", "JP: 〜ので / 〜て · CN: 因为 / 接着", "Cannot be used with imperatives (-세요) or suggestions (-읍시다).", [("날씨가 추워서 코트를 입었어요.", "nal-ssi-ga chu-wo-seo ko-teu-reul i-beo-sseo-yo.", "It was cold so I wore a coat.", "寒かったのでコートを着た")]),
                                _g("g-jiman", "A/V-지만", "Contrast", "But / However", "Stem + 지만 (OK with past -았/었지만)", "JP: 〜けれど / 〜が · CN: 但是 / 虽然…但是", "Direct, clear contrast between two clauses.", [("한국어는 어렵지만 재미있어요.", "han-gu-geo-neun eo-ryeop-jjiman jae-mi-i-sseo-yo.", "Korean is hard, but fun.", "難しいですが面白いです")]),
                                _g("g-eumyeon", "A/V-(으)면", "Condition", "If / When", "Consonant + 으면 / Vowel or ㄹ + 면", "JP: 〜たら / 〜ば / 〜と · CN: 如果…的话", "General conditional for hypotheticals or repeated habits.", [("시간이 있으면 같이 가요.", "si-ga-ni i-sseu-myeon ga-chi ga-yo.", "If you have time, let's go together.", "時間があれば一緒に行きましょう")]),
                                _g("g-nikka", "A/V-(으)니까", "Cause", "Because / Since (pairs with commands!)", "Consonant + 으니까 / Vowel or ㄹ-drop + 니까", "JP: 〜から · CN: 因为(可接祈使/建议)", "ALWAYS use -(으)니까 (not -아/어서) before -세요, -(으)ㄹ까요, -(으)ㅂ시다!", [("비가 오니까 우산을 가져가세요.", "bi-ga o-ni-kka u-sa-neul ga-jyeo-ga-se-yo.", "Since it's raining, take an umbrella.", "雨が降っているから傘を持っていって")]),
                                _g("g-myeonseo", "V-(으)면서", "Time", "While doing V1 (same subject)", "Consonant + 으면서 / Vowel or ㄹ + 면서", "JP: 〜ながら · CN: 一边…一边…", "Both actions must happen simultaneously by the same subject.", [("음악을 들으면서 산책해요.", "eu-ma-geul deu-reu-myeon-seo san-chae-kae-yo.", "I walk while listening to music.", "音楽を聴きながら散歩します")]),
                            ],
                            "quiz": [
                                {"q": "늦___ 택시를 타세요. (It's late, so take a taxi.)", "options": ["어서", "으니까", "지만"], "answer": 1, "explain": "With commands (-세요), always use -(으)니까!"},
                            ],
                        },
                        {
                            "id": "t1-w2-d2",
                            "day_label": "Day 6",
                            "title": "Desires, Requests, Ability, Permission & Obligation",
                            "textbook_ref": "Sejong 1–2 · Vitamin 1 Ch 6",
                            "est_minutes": 20,
                            "summary": "Express wants, polite favors, can/can't, may/must not, and must.",
                            "grammar": [
                                _g("g-gosipda", "V-고 싶다", "Desire", "Want to V (1st/2nd person)", "Verb stem + 고 싶어요", "JP: 〜たい · CN: 想做…", "For 3rd person, switch to V-고 싶어하다 (like JP 〜たがる).", [("서울에 가고 싶어요.", "seo-u-re ga-go si-peo-yo.", "I want to go to Seoul.", "ソウルに行きたいです")]),
                                _g("g-juseyo", "V-아/어 주세요", "Requests", "Please do V (for me/someone)", "V-아/어 주세요", "JP: 〜てください / 〜てくれますか · CN: 请帮我…", "Warmer and more natural than bare -(으)세요 when asking a favor.", [("천천히 말해 주세요.", "cheon-cheo-ni ma-rae ju-se-yo.", "Please speak slowly.", "ゆっくり話してください")]),
                                _g("g-su-itda", "V-(으)ㄹ 수 있다 / 없다", "Ability", "Can / Cannot V", "V-(으)ㄹ 수 있어요 / 없어요", "JP: 〜ことができる / できない · CN: 能 / 不能", "Expresses ability or possibility.", [("한국 신문을 읽을 수 있어요.", "han-guk sin-mu-neul il-geul su i-sseo-yo.", "I can read Korean newspapers.", "韓国の新聞を読むことができます")]),
                                _g("g-do-doeda", "V-아/어도 되다", "Permission", "May / Is okay to V", "V-아/어도 돼요?", "JP: 〜てもいい · CN: 可以做…", "Standard way to ask or grant permission.", [("여기에 앉아도 돼요?", "yeo-gi-e an-ja-do dwae-yo?", "May I sit here?", "ここに座ってもいいですか")]),
                                _g("g-myeon-andoeda", "V-(으)면 안 되다", "Prohibition", "Must not / Shouldn't V", "V-(으)면 안 돼요", "JP: 〜てはいけない · CN: 不可以… / 禁止…", "Polite prohibition or rule.", [("도서관에서 떠들면 안 돼요.", "do-seo-gwa-ne-seo tteo-deul-myeon an dwae-yo.", "You must not make noise in the library.", "騒いではいけません")]),
                                _g("g-eoya-doeda", "V-아/어야 되다 / 하다", "Obligation", "Must / Have to V", "V-아/어야 돼요 / 해요", "JP: 〜なければならない · CN: 必须 / 得…", "Everyday obligation ('have to').", [("내일 일찍 일어나야 돼요.", "nae-il il-jjik i-reo-na-ya dwae-yo.", "I have to wake up early tomorrow.", "明日早く起きなければなりません")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'May I take a photo here?': 여기서 사진을 ___?", "options": ["찍어도 돼요", "찍어야 돼요", "찍으면 안 돼요"], "answer": 0, "explain": "-아/어도 되다 = may I / is it okay to (〜てもいい)."},
                            ],
                        },
                        {
                            "id": "t1-w2-d3",
                            "day_label": "Day 7",
                            "title": "Suggestions, Time Clauses & Noun Modifiers (관형형)",
                            "textbook_ref": "Sejong 2 Ch 1–4 · Vitamin 1 Ch 7",
                            "est_minutes": 20,
                            "summary": "Suggestions, before/after/when, and the 4-way Noun Modifier system essential for reading.",
                            "grammar": [
                                _g("g-eulkkayo", "V-(으)ㄹ까요?", "Suggestions", "Shall we V? / Should I V? / I wonder if…", "Consonant + 을까요 / Vowel or ㄹ + ㄹ까요", "JP: 〜ましょうか / 〜でしょうか · CN: 我们…吧？ / 会…吗？", "With 1st person = suggestion; with 3rd person/adj = wondering aloud.", [("우리 같이 커피 마실까요?", "u-ri ga-chi keo-pi ma-sil-kka-yo?", "Shall we drink coffee together?", "一緒にコーヒーを飲みましょうか")]),
                                _g("g-eupsida", "V-(으)ㅂ시다", "Suggestions", "Let's V (formal polite)", "Consonant + 읍시다 / Vowel or ㄹ-drop + ㅂ시다", "JP: 〜ましょう · CN: 我们…吧", "Don't use with elders/bosses (use -(으)실까요? instead).", [("내일 다시 이야기합시다.", "nae-il da-si i-ya-gi-hap-ssi-da.", "Let's talk again tomorrow.", "明日また話しましょう")]),
                                _g("g-gi-jeone", "V-기 전에", "Time", "Before V-ing", "Verb stem + 기 전에 (Noun + 전에)", "JP: 〜前に · CN: …之前", "Always uses stem + 기 (never past tense).", [("자기 전에 책을 읽어요.", "ja-gi jeo-ne chae-geul il-geo-yo.", "I read a book before sleeping.", "寝る前に本を読みます")]),
                                _g("g-eun-hue", "V-(으)ㄴ 후에 / 다음에", "Time", "After V-ing", "Consonant + 은 후에 / Vowel or ㄹ-drop + ㄴ 후에", "JP: 〜た後で · CN: …之后", "Formal/clear 'after' (Noun + 후에: 식사 후에).", [("수업이 끝난 후에 만나요.", "su-eo-bi kkeun-nan hu-e man-na-yo.", "Let's meet after class ends.", "授業が終わった後で会いましょう")]),
                                _g("g-eulttae", "A/V-(으)ㄹ 때", "Time", "When / At the time of", "Present: -(으)ㄹ 때 · Past: -았/었을 때", "JP: 〜時 · CN: …的时候", "Noun + 때 (방학 때 = during vacation).", [("시간이 없을 때 김밥을 먹어요.", "si-ga-ni eop-sseul ttae gim-ppa-beul meo-geo-yo.", "When I have no time, I eat gimbap.", "時間がない時キンパを食べます")]),
                                _g("g-modifiers", "Noun Modifiers: A-(으)ㄴ / V-는 / V-(으)ㄴ / V-(으)ㄹ + N", "Modifiers", "Relative clauses ('the N that…')", "Adj: -(으)ㄴ · V-pres: -는 · V-past: -(으)ㄴ · V-fut: -(으)ㄹ", "JP: 連体形 (食べる人/食べた人) · CN: …的 + 名词", "있다/없다 words (맛있다, 재미있다) ALWAYS take -는! Master this to read Korean paragraphs fast.", [("제가 어제 본 영화가 재미있었어요.", "je-ga eo-je bon yeong-hwa-ga jae-mi-i-sseo-sseo-yo.", "The movie I watched yesterday was fun.", "昨日見た映画が面白かった")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'delicious food': ___ 음식", "options": ["맛있는", "맛있은", "맛있을"], "answer": 0, "explain": "있다/없다 adjectives always take -는 → 맛있는 음식."},
                            ],
                        },
                    ],
                },
            ],
        },
        # =========================================================
        # TOPIK 2 — 41 DISTINCT GRAMMAR POINTS
        # =========================================================
        {
            "id": "topik2",
            "badge": "TOPIK 2",
            "title": "TOPIK 2 · Sejong 2–3 & Vitamin 2 Core (41 Points)",
            "textbooks": "Dream Sower / Sejong 2–3 · Vitamin Korean 2",
            "weeks": [
                {
                    "id": "t2-w1",
                    "title": "Week 1 · Intentions, Decisions, Promises & Experience",
                    "days": [
                        {
                            "id": "t2-w1-d1",
                            "day_label": "Day 1",
                            "title": "Plans, Decisions & Promises",
                            "textbook_ref": "Sejong 2 Ch 11–14 · Vitamin 2 Ch 1",
                            "est_minutes": 20,
                            "summary": "Distinguish -(으)려고, -기로 하다, -기 위해서, -(으)ㄹ게요, and -(으)ㄹ래요.",
                            "grammar": [
                                _g("g-ryeogo", "V-(으)려고 (하다)", "Intention", "In order to / Intend to V", "Consonant + 으려고 / Vowel or ㄹ + 려고", "JP: 〜ようと思う / 〜ために · CN: 打算 / 为了", "Clause connector ('to buy bread, I went out') or ending (-(으)려고 해요 = intend to).", [("토픽 3급을 따려고 공부해요.", "to-pik sam-geu-beul tta-ryeo-go gong-bu-hae-yo.", "I'm studying to get TOPIK Level 3.", "3級を取るために勉強しています")]),
                                _g("g-giro", "V-기로 하다", "Intention", "Decide / Agree to V", "Usually past: V-기로 했어요", "JP: 〜ことにする / 〜ことにした · CN: 决定做…", "Stronger commitment than -(으)려고 하다.", [("매일 짧은 글을 읽기로 했어요.", "mae-il jjal-beun geu-reul il-kki-ro hae-sseo-yo.", "I decided to read a short text every day.", "毎日短い文を読むことにした")]),
                                _g("g-giwihaeseo", "V-기 위해서 / N-을/를 위해서", "Intention", "For the sake of / In order to", "V-기 위해서 · N-을/를 위해서", "JP: 〜ために · CN: 为了…", "More formal/weighty than -(으)려고; staple of TOPIK reading.", [("건강을 위해서 매일 걸어요.", "geon-gang-eul wi-hae-seo mae-il geo-reo-yo.", "I walk every day for my health.", "健康のために毎日歩きます")]),
                                _g("g-eulkeyo", "V-(으)ㄹ게요", "Intention", "I will V (promise/volunteering to listener)", "1st person ONLY! V-(으)ㄹ게요", "JP: 〜しますね (約束・申し出) · CN: 我会…(向对方承诺)", "Always involves the listener ('I'll call you later': 나중에 연락할게요).", [("도착하면 바로 연락할게요.", "do-cha-ka-myeon ba-ro yeol-la-kal-kke-yo.", "I'll contact you right when I arrive.", "着いたらすぐ連絡しますね")]),
                                _g("g-eullaeyo", "V-(으)ㄹ래요", "Desire", "I wanna V / Do you wanna V? (casual polite)", "V-(으)ㄹ래요 (1st/2nd person)", "JP: 〜したい / 〜する？ · CN: 我想… / 你要…吗？", "More conversational than -고 싶다; don't use with elders.", [("점심에 냉면 먹을래요?", "jeom-si-me naeng-myeon meo-geul-lae-yo?", "Wanna eat naengmyeon for lunch?", "冷麺食べる？")]),
                                _g("g-aboda", "V-아/어 보다", "Experience", "Try doing V", "V-아/어 봐요 / 봤어요", "JP: 〜てみる · CN: 试着做…", "Combine with -세요 for friendly recommendations: 꼭 먹어 보세요!", [("이 옷을 한번 입어 봐도 돼요?", "i o-seul han-beon i-beo bwa-do dwae-yo?", "May I try on these clothes?", "一度着てみてもいいですか")]),
                            ],
                            "quiz": [
                                {"q": "Promise to a friend: 'I'll clean the room!' 제가 방을 청소___.", "options": ["할게요", "하기로 해요", "해 봤어요"], "answer": 0, "explain": "-(으)ㄹ게요 expresses a promise/volunteering to the listener."},
                            ],
                        },
                        {
                            "id": "t2-w1-d2",
                            "day_label": "Day 2",
                            "title": "Experience, Ongoing States & Auxiliary Verbs",
                            "textbook_ref": "Sejong 2–3 · Vitamin 2 Ch 2",
                            "est_minutes": 20,
                            "summary": "The auxiliary verb quartet that maps directly onto Japanese 〜たことがある, 〜ている, 〜ておく, 〜てしまう.",
                            "grammar": [
                                _g("g-jeok", "V-(으)ㄴ 적이 있다 / 없다", "Experience", "Have (never) experienced V", "V-(으)ㄴ 적이 있어요/없어요", "JP: 〜たことがある / ない · CN: 曾经做过 / 没做过", "Often combined with -아/어 보다: 가 본 적이 있어요.", [("제주도에 가 본 적이 없어요.", "je-ju-do-e ga bon jeo-gi eop-sseo-yo.", "I have never been to Jeju Island.", "済州島に行ったことがありません")]),
                                _g("g-goitda", "V-고 있다", "Aspect", "Be in the middle of V-ing / wearing", "V-고 있어요", "JP: 〜ている (進行・着用) · CN: 正在… / 穿着…", "Used for active actions AND wearing (입고 있다, 쓰고 있다, 신고 있다).", [("지금 세종 3권을 공부하고 있어요.", "ji-geum se-jong sam-gwo-neul gong-bu-ha-go i-sseo-yo.", "I'm currently studying Sejong 3.", "今セジョン3巻を勉強しています")]),
                                _g("g-aoitda", "V-아/어 있다", "Aspect", "Be in a resulting state (intransitive!)", "Intransitive verbs ONLY: 앉아 있다, 서 있다, 열려 있다", "JP: 〜ている (結果の状態) · CN: …着(状态持续)", "Contrast with -고 있다: 문을 열고 있어요 (opening it now) vs 문이 열려 있어요 (is open).", [("창문이 열려 있어요.", "chang-mu-ni yeol-lyeo i-sseo-yo.", "The window is open.", "窓が開いています")]),
                                _g("g-nota", "V-아/어 놓다 / 두다", "Aspect", "Do V in advance / leave V done", "V-아/어 놓았어요 (놨어요) / 두었어요 (뒀어요)", "JP: 〜ておく · CN: 提前做好 / 放着", "Exact twin of Japanese 〜ておく!", [("미리 표를 예매해 놨어요.", "mi-ri pyo-reul ye-mae-hae nwa-sseo-yo.", "I booked the tickets in advance.", "事前にチケットを予約しておきました")]),
                                _g("g-beorida", "V-아/어 버리다", "Aspect", "End up doing V completely / regret or relief", "V-아/어 버렸어요", "JP: 〜てしまう · CN: …掉了 / 彻底…了", "Exact twin of Japanese 〜てしまう (regret: 잊어버렸어요; relief: 다 끝내 버렸어요).", [("우산을 버스에 두고 내려 버렸어요.", "u-sa-neul beo-sseu-e du-go nae-ryeo beo-ryeo-sseo-yo.", "I ended up leaving my umbrella on the bus!", "バスに置き忘れてしまった")]),
                                _g("g-dongan", "V-는 동안 / N 동안", "Time", "During / While", "Verb + 는 동안 · Noun + 동안", "JP: 〜間(あいだ) · CN: 在…期间", "Unlike -(으)면서, the two clauses CAN have different subjects!", [("제가 요리하는 동안 친구가 청소했어요.", "je-ga yo-ri-ha-neun dong-an chin-gu-ga cheong-so-hae-sseo-yo.", "While I cooked, my friend cleaned.", "私が料理している間に友達が掃除した")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'I prepared dinner in advance (作っておいた)': 저녁을 미리 만들어 ___.", "options": ["놨어요", "버렸어요", "있어요"], "answer": 0, "explain": "-아/어 놓다/두다 = 〜ておく (do in advance)."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w2",
                    "title": "Week 2 · Background, Causes, Time Elapsed & Choice",
                    "days": [
                        {
                            "id": "t2-w2-d1",
                            "day_label": "Day 3",
                            "title": "Background -(으)ㄴ/는데, Thanks-to, Time Elapsed & Choices",
                            "textbook_ref": "Sejong 3 Ch 1–5 · Vitamin 2 Ch 3",
                            "est_minutes": 20,
                            "summary": "Core Sejong 3 connectors that glue natural spoken and written Korean together.",
                            "grammar": [
                                _g("g-neunde", "A-(으)ㄴ데 / V-는데 / N-인데", "Connectors", "Sets background / soft 'but' / 'and so…'", "V + 는데 · A + (으)ㄴ데 · N + 인데", "JP: 〜んですが / 〜けれど · CN: …但是 / (铺垫)", "Most versatile connector in Korean — sets context before requests, questions, or contrasts.", [("한국어를 배우고 있는데 읽기가 좀 어려워요.", "han-gu-geo-reul bae-u-go in-neun-de il-kki-ga jom eo-ryeo-wo-yo.", "I'm learning Korean, and reading is a bit hard.", "習っているんですが、読むのが少し難しいです")]),
                                _g("g-ttaemune", "A/V-기 때문에 / N 때문에", "Cause", "Because (clear objective cause)", "A/V-기 때문에 · N 때문에 (no commands!)", "JP: 〜ため / 〜せいで · CN: 因为…", "Stronger, clearer cause than -아/어서; very common in written Korean.", [("눈이 많이 왔기 때문에 길이 막혀요.", "nu-ni ma-ni wat-kki ttae-mu-ne gi-ri ma-kyeo-yo.", "Because it snowed heavily, the road is jammed.", "雪がたくさん降ったため道が混んでいます")]),
                                _g("g-deokbune", "V-(으)ㄴ/는 덕분에 / N 덕분에", "Cause", "Thanks to… (positive result ONLY!)", "N 덕분에 · V-(으)ㄴ 덕분에", "JP: 〜おかげで · CN: 多亏了…", "Exact twin of Japanese 〜おかげで. Opposite (negative blame) is -는 탓에.", [("친구 덕분에 한국에 빨리 적응했어요.", "chin-gu deok-ppu-ne han-gu-ge ppal-li jeo-geung-hae-sseo-yo.", "Thanks to my friend, I adapted to Korea quickly.", "友達のおかげで早く適応しました")]),
                                _g("g-eunji", "V-(으)ㄴ 지 (Time) 되다", "Time", "It has been [time] since V", "V-(으)ㄴ 지 + duration + 됐어요/넘었어요", "JP: 〜てから(期間)になる · CN: 做…已经(多久)了", "Always put a space before 지!", [("한국어를 배운 지 1년이 됐어요.", "han-gu-geo-reul bae-un ji il-lyeo-ni dwae-sseo-yo.", "It's been 1 year since I started learning Korean.", "韓国語を習ってから1年になります")]),
                                _g("g-geona", "A/V-거나 / N-(이)나", "Choice", "Or (actions/states vs nouns)", "Verb/Adj + 거나 · Noun + (이)나", "JP: 〜たり〜たり / 〜か · CN: 或者…或者…", "Lists alternatives cleanly.", [("주말에 영화를 보거나 카페에 가요.", "ju-ma-re yeong-hwa-reul bo-geo-na ka-pe-e ga-yo.", "On weekends I watch movies or go to cafés.", "映画を見たりカフェに行ったりします")]),
                                _g("g-deunji", "A/V-든지 / N-(이)든지", "Choice", "Whether… or… / Any (doesn't matter which)", "A/V-든지 (often paired with 뭐든지, 언제든지)", "JP: 〜ても〜ても / 何でも · CN: 无论…还是…", "Emphasizes indifference between choices.", [("언제든지 연락하세요.", "eon-je-deun-ji yeol-la-ka-se-yo.", "Feel free to contact me anytime.", "いつでも連絡してください")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'Thanks to your help (おかげで)': 도와주신 ___ 잘 끝났어요.", "options": ["덕분에", "때문에", "동안"], "answer": 0, "explain": "덕분에 = thanks to (positive cause, 〜おかげで)."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w3",
                    "title": "Week 3 · Halfway Sejong 3: Changes, Guesses & Soft Questions",
                    "is_current_week": True,
                    "days": [
                        {
                            "id": "t2-w3-d1",
                            "day_label": "Day 4 · YOU ARE HERE",
                            "title": "State Changes (-게 되다, -아/어지다), Sequences (-고 나서) & Habits",
                            "textbook_ref": "Sejong 3 Ch 6–8 (Dream Sower) · Vitamin 2 Ch 4",
                            "est_minutes": 20,
                            "is_current_day": True,
                            "summary": "Right at your Sejong 3 midpoint! Every pattern here appears constantly in TOPIK 2–3.",
                            "grammar": [
                                _g("g-gedoeda", "V-게 되다", "Change", "Come to / End up / Turn out to V", "Verb stem + 게 됐어요", "JP: 〜ようになる / 〜ことになる · CN: 变得… / 结果…", "Twin of JP 〜ようになる (gradual change) & 〜ことになる (external decision).", [("다음 달에 서울로 출장을 가게 됐어요.", "da-eum da-re seo-ul-lo chul-jang-eul ga-ge dwae-sseo-yo.", "It turned out I'm going on a business trip to Seoul next month.", "ソウルへ出張に行くことになりました")]),
                                _g("g-aojida", "A-아/어지다", "Change", "Become [Adjective]", "Adjective stem + 아/어져요 / 졌어요", "JP: 〜くなる / 〜になる · CN: 变得(形容词)", "Turns adjectives into verbs of change (따뜻하다 → 따뜻해지다, 좋아지다).", [("날씨가 점점 따뜻해지고 있어요.", "nal-ssi-ga jeom-jeom tta-tteu-tae-ji-go i-sseo-yo.", "The weather is gradually getting warmer.", "天気がだんだん暖かくなっています")]),
                                _g("g-gonaseo", "V-고 나서", "Time", "After completely finishing V1", "Verb stem + 고 나서", "JP: 〜てから · CN: 做完…以后", "Stronger completion boundary than plain -고.", [("숙제를 다 하고 나서 쉬었어요.", "suk-jje-reul da ha-go na-seo swi-eo-sseo-yo.", "After finishing all my homework, I rested.", "宿題を全部してから休みました")]),
                                _g("g-gonhada", "V-곤 하다", "Habits", "Often do / Used to do", "V-곤 해요 (present habit) / 했어요 (past)", "JP: よく〜する / よく〜したものだ · CN: 常常… / 过去常…", "Great for nostalgic or recurring habits.", [("스트레스를 받으면 매운 음식을 먹곤 해요.", "seu-teu-re-seu-reul ba-deu-myeon mae-un eum-si-geul meok-kkon hae-yo.", "When stressed, I often eat spicy food.", "ストレスがたまると辛いものをよく食べます")]),
                                _g("g-gidohada", "V-기도 하다", "Habits", "Also do / Sometimes even do", "A/V-기도 해요", "JP: 〜することもある · CN: 也做… / 有时也…", "Adds another trait or occasional habit.", [("집에서 요리하기도 하고 배달시키기도 해요.", "ji-be-seo yo-ri-ha-gi-do ha-go bae-dal-ssi-ki-gi-do hae-yo.", "I sometimes cook at home and sometimes order delivery.", "料理することもあるし出前を頼むこともある")]),
                                _g("g-neungil", "V-는 길이다 / 길에", "Time", "Be on the way to / On the way", "가다/오다/퇴근하다 + 는 길이에요 / 길에", "JP: 〜途中だ / 〜途中で · CN: 在去…的路上", "Used with movement verbs.", [("집에 가는 길에 빵을 샀어요.", "ji-be ga-neun gi-re ppang-eul sa-sseo-yo.", "I bought bread on my way home.", "家に帰る途中でパンを買った")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'It got warmer (暖かくなった)': 날씨가 따뜻___.", "options": ["해졌어요", "하게 됐어요", "하곤 했어요"], "answer": 0, "explain": "Adjective + -아/어지다 → 따뜻해졌어요 (verbs take -게 되다)."},
                            ],
                        },
                        {
                            "id": "t2-w3-d2",
                            "day_label": "Day 5",
                            "title": "Guesses, Appearances, Skills & Soft Questions",
                            "textbook_ref": "Sejong 3 Ch 8–10 · Vitamin 2 Ch 5",
                            "est_minutes": 20,
                            "summary": "All 6 ways Koreans express guesses, appearances, skills, and polite questions.",
                            "grammar": [
                                _g("g-geotgatda", "A-(으)ㄴ / V-는 / -(으)ㄹ 것 같다", "Guess", "Seems like / I think (soft opinion)", "Adj: -(으)ㄴ · V-pres: -는 · Fut/Guess: -(으)ㄹ 것 같아요", "JP: 〜みたいだ / 〜と思う · CN: 好像… / 我觉得…", "Everyday soft opinion/guess marker.", [("내일은 비가 올 것 같아요.", "nae-i-reun bi-ga ol kkeot ga-ta-yo.", "It looks like it'll rain tomorrow.", "明日は雨が降りそうです")]),
                                _g("g-naboda", "V-나 보다 / A-(으)ㄴ가 보다", "Guess", "Must be / Looks like (from evidence!)", "Verb + 나 보다 · Adj + (으)ㄴ가 보다", "JP: 〜ようだ / 〜らしい (根拠あり) · CN: 看来…(有依据)", "Stronger evidence-based deduction than -것 같다.", [("길이 젖어 있어요. 밤에 비가 왔나 봐요.", "gi-ri jeo-jeo i-sseo-yo. ba-me bi-ga wan-na bwa-yo.", "The road is wet. It must have rained last night.", "夜に雨が降ったみたいです")]),
                                _g("g-aoboida", "A-아/어 보이다", "Guess", "Looks [Adjective] (visual impression)", "Adjective stem + 아/어 보여요", "JP: 〜そうに見える · CN: 看起来很…", "Only attaches to adjectives based on visual appearance.", [("오늘 아주 피곤해 보여요.", "o-neul a-ju pi-go-nae bo-yeo-yo.", "You look very tired today.", "今日はとても疲れて見えます")]),
                                _g("g-jul-alda", "V-(으)ㄹ 줄 알다 / 모르다", "Ability", "Know how to V / Thought that…", "Skill: -(으)ㄹ 줄 알아요 · Mistaken thought: -(으)ㄴ/는 줄 알았어요", "JP: 〜方を知っている / 〜と思った · CN: 会做… / 以为…", "Watch both meanings: 운전할 줄 알아요 (can drive) vs 올 줄 몰랐어요 (didn't expect you'd come).", [("김치를 만들 줄 알아요?", "gim-chi-reul man-deul jjul a-ra-yo?", "Do you know how to make kimchi?", "キムチの作り方を知っていますか")]),
                                _g("g-nayo", "V-나요? / A-(으)ㄴ가요?", "Endings", "Soft, polite question", "Verb/있다/없다 + 나요? · Adj + (으)ㄴ가요?", "JP: 〜でしょうか / 〜んですか(丁寧) · CN: …吗？(委婉)", "Gentler than plain -아/어요? when asking strangers or elders.", [("혹시 지금 시간 있나요?", "hok-ssi ji-geum si-gan in-na-yo?", "By any chance, do you have time right now?", "もしかして今お時間ありますか")]),
                                _g("g-gosipeohada", "V-고 싶어하다", "Desire", "He/She wants to V (3rd person!)", "Verb stem + 고 싶어해요", "JP: 〜たがる / 〜たがっている · CN: (第三人称)想做…", "Exact twin of Japanese 〜たがる.", [("동생이 강아지를 키우고 싶어해요.", "dong-saeng-i gang-a-ji-reul ki-u-go si-peo-hae-yo.", "My younger sibling wants to raise a puppy.", "弟が子犬を飼いたがっています")]),
                            ],
                            "quiz": [
                                {"q": "Your friend looks happy visually: 오늘 정말 행복___.", "options": ["해 보여요", "한가 봐요", "할 줄 알아요"], "answer": 0, "explain": "Visual impression of an adjective uses -아/어 보이다 → 행복해 보여요."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t2-w4",
                    "title": "Week 4 · Conversational Nuance Endings & Indirect Quotations",
                    "days": [
                        {
                            "id": "t2-w4-d1",
                            "day_label": "Day 6",
                            "title": "The 5 Essential Conversational Endings (-거든요, -잖아요, -네요, -군요, -지요, -는걸요)",
                            "textbook_ref": "Sejong 3 Ch 11–13 · Vitamin 2 Ch 6",
                            "est_minutes": 20,
                            "summary": "Master the subtle speaker-listener nuances that make Korean sound 100% natural.",
                            "grammar": [
                                _g("g-geodeunyo", "A/V-거든요", "Endings", "You see, it's because… (NEW info to listener)", "A/V + 거든요 · N + (이)거든요", "JP: 〜んですよ (相手が知らない理由) · CN: 因为…嘛(对方不知道)", "Never confuse with -잖아요! 거든요 = listener DOESN'T know; 잖아요 = listener ALREADY knows.", [("내일 시험이 있거든요. 그래서 못 가요.", "nae-il si-heo-mi it-kkeo-deu-nyo. geu-rae-seo mot kka-yo.", "You see, I have an exam tomorrow. So I can't go.", "明日試験があるんですよ")]),
                                _g("g-janhayo", "A/V-잖아요", "Endings", "You know… / Come on, obviously… (SHARED info)", "A/V + 잖아요 · N + (이)잖아요", "JP: 〜じゃないですか · CN: 不是…嘛(双方都知道)", "Exact twin of Japanese 〜じゃないですか!", [("어제 제가 말했잖아요!", "eo-je je-ga ma-rae-jja-na-yo!", "I told you yesterday, remember!", "昨日私が言ったじゃないですか！")]),
                                _g("g-neyo", "A/V-네요", "Endings", "Oh! Wow! (immediate personal realization)", "Stem + 네요 (ㄹ drops: 살다→사네요)", "JP: 〜ですね！(感嘆) · CN: 真…呀！(亲身感叹)", "Used for something you just noticed firsthand.", [("한국어를 정말 잘하시네요!", "han-gu-geo-reul jeong-mal ja-ra-si-ne-yo!", "Wow, you speak Korean really well!", "韓国語がとてもお上手ですね！")]),
                                _g("g-gunyo", "V-는군요 / A-군요", "Endings", "Oh, I see…! (realization from info/inference)", "Verb + 는군요 · Adj + 군요 · Past + 았/었군요", "JP: 〜なんですね / 〜だなあ · CN: 原来如此啊！", "Slightly more reflective or based on what someone just told you.", [("아, 일본어도 할 줄 아시는군요!", "a, il-bo-neo-do hal jjul a-si-neun-gu-nyo!", "Oh, so you know Japanese too!", "あ、日本語もおできになるんですね！")]),
                                _g("g-jiyo", "A/V-지요? (-죠?)", "Endings", "Right? / Isn't it? (seeking agreement)", "Stem + 지요? (spoken: 죠?)", "JP: 〜ですよね？ · CN: …对吧？ / …不是吗？", "Confirms shared knowledge or gently asks for agreement.", [("오늘 날씨가 정말 좋죠?", "o-neul nal-ssi-ga jeong-mal jo-cho?", "The weather is really nice today, isn't it?", "今日本当にいい天気ですよね？")]),
                                _g("g-neungeolyo", "V-는걸요 / A-(으)ㄴ걸요", "Endings", "Actually… / Surprisingly… (mild counter/exclamation)", "Verb + 는걸요 · Adj + (으)ㄴ걸요", "JP: 〜ですよ(意外・軽い反論) · CN: 其实…呢", "Soft, warm way to express pleasant surprise or gentle disagreement.", [("생각보다 어렵지 않은걸요.", "saeng-gak-ppo-da eo-ryeop-jji a-neun-geol-lyo.", "Actually, it's not as hard as I thought!", "思ったより難しくないですよ")]),
                            ],
                            "quiz": [
                                {"q": "Both you and your friend know it's raining: 지금 비가 오___! (JP: 降ってるじゃない!)", "options": ["거든요", "잖아요", "네요"], "answer": 1, "explain": "Shared knowledge between speaker & listener uses -잖아요."},
                            ],
                        },
                        {
                            "id": "t2-w4-d2",
                            "day_label": "Day 7",
                            "title": "Indirect Quotation & Hearsay (4-Way System + -답니다 / -데요)",
                            "textbook_ref": "Sejong 3 Ch 13–14 · Vitamin 2 Ch 7",
                            "est_minutes": 20,
                            "summary": "The Sejong 3 boss level — once you see 다→대, 라→래, 냐→냬, 자→재, it clicks forever.",
                            "grammar": [
                                _g("g-daeyo", "V-ㄴ/는다고 하다 (-ㄴ/는대요) · A-다고 하다 (-대요)", "Quotes", "Said that / Heard that (Statements)", "V-pres: -ㄴ/는대요 · Adj: -대요 · Past: -았/었대요", "JP: 〜そうだ / 〜と言っていた · CN: 听说… / 说…", "Most frequent hearsay pattern in daily Korean.", [("내일 눈이 온대요.", "nae-il nu-ni on-dae-yo.", "I heard it's going to snow tomorrow.", "明日雪が降るそうです")]),
                                _g("g-raeyo-n", "N-(이)라고 하다 (-(이)래요)", "Quotes", "Said it is [Noun] / Called [Noun]", "Consonant + 이래요 / Vowel + 래요", "JP: 〜だそうだ / 〜という · CN: 说是(名词) / 叫做…", "Also used to introduce names: 저는 김민수라고 해요.", [("그 사람이 새 팀장님이래요.", "geu sa-ra-mi sae tim-jang-ni-mi-rae-yo.", "They say that person is the new team lead.", "新しいチーム長だそうです")]),
                                _g("g-raeyo-cmd", "V-(으)라고 하다 (-(으)래요)", "Quotes", "Told [someone] to V (Commands)", "Consonant + 으래요 / Vowel or ㄹ + 래요 (주다→달래요!)", "JP: 〜しろと言った · CN: 叫(某人)做…", "Special rule: when quoting a request for the speaker ('give me'), use 달라고 하다!", [("의사가 푹 쉬래요.", "ui-sa-ga puk swi-rae-yo.", "The doctor told me to rest well.", "医者がゆっくり休めと言いました")]),
                                _g("g-nyaeyo", "A/V-(으/느)냐고 하다 (-냬요)", "Quotes", "Asked whether / what… (Questions)", "Spoken shortcut: -냐고 해요 → -냬요", "JP: 〜かと聞いた · CN: 问是否…", "In casual speech, -냐고 works across verbs and adjectives.", [("친구가 언제 오냬요.", "chin-gu-ga eon-je o-nyae-yo.", "My friend asked when you're coming.", "友達がいつ来るかって")]),
                                _g("g-jaeyo", "V-자고 하다 (-재요)", "Quotes", "Suggested 'let's V'", "Verb stem + 자고 해요 → 재요", "JP: 〜しようと言った · CN: 提议一起…", "Quotes suggestions/invitations.", [("친구가 같이 영화 보재요.", "chin-gu-ga ga-chi yeong-hwa bo-jae-yo.", "My friend says let's watch a movie together.", "一緒に映画を見ようって")]),
                                _g("g-damnid-deyo", "A/V-답니다 & A/V-데요", "Endings", "Gentle storytelling/fact (-답니다) · Direct past observation (-데요)", "A/V-답니다 (warm/written) · A/V-데요 (I personally saw/felt!)", "JP: 〜だそうです(優しい語り) / 〜でしたよ(直接体験) · CN: (温和陈述) / (亲眼所见)", "Both appear on your Xiaohongshu chart! -데요 = 'I went there and saw it was…'.", [("그 식당 음식이 정말 맛있데요.", "geu sik-ttang eum-si-gi jeong-mal ma-sit-tte-yo.", "(I tried it and) that restaurant's food was really delicious!", "行ってみたら本当に美味しかったですよ")]),
                            ],
                            "quiz": [
                                {"q": "Quote a suggestion ('Let's eat together'): 친구가 같이 밥 ___.", "options": ["먹대요", "먹래요", "먹재요"], "answer": 2, "explain": "-자고 해요 contracts to -재요 → 먹재요!"},
                            ],
                        },
                    ],
                },
            ],
        },
        # =========================================================
        # TOPIK 3 — 30 DISTINCT LOWER-INTERMEDIATE POINTS
        # =========================================================
        {
            "id": "topik3",
            "badge": "TOPIK 3",
            "title": "TOPIK 3 · Lower Intermediate (Sejong 4 / Vitamin 3)",
            "textbooks": "Sejong 4 · Vitamin 3 · TOPIK II Core",
            "weeks": [
                {
                    "id": "t3-w1",
                    "title": "Week 1 · Negative Causes, Concessions & Contrasts",
                    "days": [
                        {
                            "id": "t3-w1-d1",
                            "day_label": "Day 1",
                            "title": "Negative Causes & Close Calls (-느라고, -는 바람에, -는 탓에, -(으)ㄹ 뻔하다)",
                            "textbook_ref": "Sejong 4 Ch 1–2 · Vitamin 3 Ch 1",
                            "est_minutes": 25,
                            "summary": "The 4 classic TOPIK II 'why something went wrong' patterns.",
                            "grammar": [
                                _g("g-neurago", "V-느라고", "Cause", "Because I was busy doing V (same subj, neg result)", "Action verb + 느라고 (NO past tense!)", "JP: 〜するのに(忙しくて) · CN: 因为忙着做…(导致没能…)", "Both clauses must share the same subject; result is negative.", [("시험 공부를 하느라고 잠을 못 잤어요.", "si-heom gong-bu-reul ha-neu-ra-go ja-meul mot jja-sseo-yo.", "I was so busy studying that I couldn't sleep.", "勉強をしていて寝られなかった")]),
                                _g("g-barame", "V-는 바람에", "Cause", "Because V unexpectedly happened (neg result)", "Verb + 는 바람에 (any subject, past result)", "JP: 〜したせいで(急に) · CN: 因为(突然)…导致", "Unexpected external trigger causing a negative outcome.", [("갑자기 비가 오는 바람에 옷이 다 젖었어요.", "gap-jja-gi bi-ga o-neun ba-ra-me o-si da jeo-jeo-sseo-yo.", "Because it suddenly rained, my clothes got soaked.", "急に雨が降ったせいで濡れた")]),
                                _g("g-tase", "A/V-(으)ㄴ/는 탓에 / N 탓에", "Cause", "Because of / Blaming (negative cause)", "N 탓에 · V-(으)ㄴ/는 탓에", "JP: 〜せいで · CN: 都怪… / 因为…(负面)", "Direct opposite of 덕분에 (thanks to).", [("잠이 부족한 탓에 실수를 했어요.", "ja-mi bu-jo-kan ta-se sil-ssu-reul hae-sseo-yo.", "Because of lack of sleep, I made a mistake.", "睡眠不足のせいでミスをした")]),
                                _g("g-ppeonhada", "V-(으)ㄹ 뻔하다", "Nuance", "Almost did V (close call!)", "Always past: V-(으)ㄹ 뻔했어요", "JP: 〜するところだった · CN: 差点儿…", "Exact twin of Japanese 〜するところだった!", [("늦잠을 자서 비행기를 놓칠 뻔했어요.", "neut-jja-meul ja-seo bi-haeng-gi-reul no-chil ppeo-nae-sseo-yo.", "I overslept and almost missed my flight!", "寝坊して飛行機に乗り遅れるところだった")]),
                                _g("g-giman", "V-기만 하면 되다", "Condition", "All you have to do is V", "Verb stem + 기만 하면 돼요", "JP: 〜さえすればいい · CN: 只要做…就可以", "Reassuring 'just do this one thing'.", [("여기에 이름만 쓰기만 하면 돼요.", "yeo-gi-e i-reum-man sseu-gi-man ha-myeon dwae-yo.", "All you need to do is write your name here.", "名前を書くだけでいいです")]),
                            ],
                            "quiz": [
                                {"q": "지하철이 고장 나___ 지각했어요. (Different subjects, sudden event)", "options": ["느라고", "는 바람에", "기만 하면"], "answer": 1, "explain": "Unexpected event with a different subject → -는 바람에!"},
                            ],
                        },
                        {
                            "id": "t3-w1-d2",
                            "day_label": "Day 2",
                            "title": "Concession & Contrast (-아/어도, -는데도, -반면에, -기는 하지만, -기는커녕)",
                            "textbook_ref": "Sejong 4 Ch 3–4 · Vitamin 3 Ch 2",
                            "est_minutes": 25,
                            "summary": "Express 'even though', 'whereas', 'admittedly… but', and 'far from…'.",
                            "grammar": [
                                _g("g-aodo", "A/V-아/어도", "Contrast", "Even if / Even though", "Stem + 아/어도 (often with 아무리…)", "JP: 〜ても · CN: 即使…也…", "Everyday concession (stronger written cousin: -(으)ㄹ지라도).", [("아무리 바빠도 아침은 꼭 먹어요.", "a-mu-ri ba-ppa-do a-chi-meun kkok meo-geo-yo.", "No matter how busy I am, I always eat breakfast.", "いくら忙しくても朝ご飯は食べます")]),
                                _g("g-neundedo", "A/V-(으)ㄴ/는데도 (불구하고)", "Contrast", "Despite / Even though (factual surprise!)", "V-는데도 · A-(으)ㄴ데도", "JP: 〜のに / 〜にもかかわらず · CN: 明明…却…", "Stronger than -지만; highlights an unexpected outcome.", [("약을 먹었는데도 열이 안 내려요.", "ya-geul meo-geon-neun-de-do yeo-ri an nae-ryeo-yo.", "Even though I took medicine, my fever won't go down.", "薬を飲んだのに熱が下がりません")]),
                                _g("g-banmyeone", "A/V-(으)ㄴ/는 반면에", "Contrast", "Whereas / On the other hand", "V-는 반면에 · A-(으)ㄴ 반면에", "JP: 〜反面 / 〜一方で · CN: 反面 / 而另一方面", "Huge TOPIK II essay favorite for comparing pros/cons!", [("도시는 편리한 반면에 생활비가 비싸요.", "do-si-neun pyeol-li-han ban-myeo-ne saeng-hwal-bi-ga bi-ssa-yo.", "Cities are convenient, whereas living costs are high.", "都市は便利な反面、生活費が高いです")]),
                                _g("g-gineun-hajiman", "A/V-기는 하지만", "Contrast", "It IS true that…, but…", "Stem + 기는 하지만 (or -기는 한데)", "JP: 〜ことは〜が · CN: 虽然确实…但是…", "Concedes point A before pivoting to point B.", [("그 가방이 예쁘기는 하지만 너무 비싸요.", "geu ga-bang-i ye-ppeu-gi-neun ha-ji-man neo-mu bi-ssa-yo.", "That bag IS pretty, but it's way too expensive.", "可愛いことは可愛いですが高すぎます")]),
                                _g("g-keonyeong", "N-은/는커녕 · V-기는커녕", "Contrast", "Far from… / Let alone…", "N-은/는커녕 · V-기는커녕", "JP: 〜どころか · CN: 别说…就连…也…", "Exact twin of Japanese 〜どころか!", [("휴가는커녕 주말에도 일해야 돼요.", "hyu-ga-neun-keo-nyeong ju-ma-re-do i-rae-ya dwae-yo.", "Far from a vacation, I even have to work on weekends.", "休暇どころか週末も働かなければならない")]),
                                _g("g-ppunman-anira", "A/V-(으)ㄹ 뿐만 아니라 / -는 데다가", "Connectors", "Not only… but also / On top of that", "N뿐만 아니라 · A/V-(으)ㄹ 뿐만 아니라 · -는 데다가", "JP: 〜だけでなく / 〜上に · CN: 不仅…而且… / 再加上", "Staple TOPIK II essay builders.", [("그 식당은 맛있을 뿐만 아니라 가격도 싸요.", "geu sik-ttang-eun ma-si-sseul ppun-man a-ni-ra ga-gyeok-tto ssa-yo.", "That restaurant is not only delicious, it's also cheap.", "美味しいだけでなく値段も安いです")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'Far from resting (休むどころか), I worked all night': 쉬___ 밤새 일했어요.", "options": ["기는커녕", "는 반면에", "기만 하면"], "answer": 0, "explain": "-기는커녕 = 〜どころか (far from…)."},
                            ],
                        },
                    ],
                },
                {
                    "id": "t3-w2",
                    "title": "Week 2 · Conditions, Shifts, Attitudes & Formal Nuances",
                    "days": [
                        {
                            "id": "t3-w2-d1",
                            "day_label": "Day 3",
                            "title": "Process & Conditions (-다 보면, -다가, -았/었다가, -(으)ㄹ수록, -(으)려면, -는 한)",
                            "textbook_ref": "Sejong 4 Ch 5–6 · Vitamin 3 Ch 3",
                            "est_minutes": 25,
                            "summary": "Dynamic shifts, 'the more… the more…', and 'as long as / if you want to'.",
                            "grammar": [
                                _g("g-dabomyeon", "V-다 보면", "Condition", "If you keep doing V, eventually…", "Verb stem + 다 보면", "JP: 〜し続けていると / 〜ているうちに · CN: 如果一直做…的话(自然就会…)", "Positive, natural progression pattern.", [("매일 읽다 보면 읽기 속도가 빨라질 거예요.", "mae-il ik-tta bo-myeon il-kki sok-tto-ga ppal-la-jil kkeo-ye-yo.", "If you keep reading daily, your reading speed will improve.", "毎日読んでいるうちに速くなりますよ")]),
                                _g("g-daga", "V-다가", "Time", "While doing V1, interrupted / switched to V2", "Verb stem + 다가 (same subject)", "JP: 〜ていて(途中で) · CN: 做着做着(突然/转而)…", "With past -았/었다가 = finished V1 then reversed it (갔다가 왔어요 = went and came back).", [("책을 읽다가 잠이 들었어요.", "chae-geul ik-tta-ga ja-mi deu-reo-sseo-yo.", "I fell asleep while reading a book.", "本を読んでいて眠ってしまった")]),
                                _g("g-eulsurok", "A/V-(으)ㄹ수록", "Condition", "The more…, the more…", "Consonant + 을수록 / Vowel or ㄹ + ㄹ수록", "JP: 〜ば〜ほど · CN: 越…越…", "Often doubled: 볼수록 (the more you look), 갈수록 (as time goes on).", [("한국어는 배울수록 재미있어요.", "han-gu-geo-neun bae-ul-ssu-rok jae-mi-i-sseo-yo.", "The more I learn Korean, the more fun it is.", "学べば学ぶほど面白いです")]),
                                _g("g-ryeomyeon", "V-(으)려면", "Condition", "If you intend / want to V", "Short for -(으)려고 하면", "JP: 〜しようとするなら · CN: 如果想做…的话", "Pairs naturally with -아/어야 돼요 ('if you want to X, you must Y').", [("토픽에 합격하려면 매일 연습해야 돼요.", "to-pi-ge hap-kkyeo-ka-ryeo-myeon mae-il yeon-seu-pae-ya dwae-yo.", "If you want to pass TOPIK, you must practice daily.", "合格しようとするなら毎日練習しないと")]),
                                _g("g-neunhan", "A/V-(으)ㄴ/는 한 & 될 수 있는 대로", "Condition", "As long as / As much as possible", "가능한 한 · 내가 아는 한 · 될 수 있는 대로", "JP: 〜限り / できるだけ · CN: 只要… / 尽可能", "Both appear on your Xiaohongshu chart!", [("될 수 있는 대로 빨리 답장할게요.", "doel su in-neun dae-ro ppal-li dap-jjang-hal-kke-yo.", "I will reply as soon as possible.", "できるだけ早く返信しますね")]),
                                _g("g-dorok", "V-도록", "Intention", "So that / To the point that", "Verb stem + 도록", "JP: 〜ように · CN: 为了让… / 直到…程度", "Exact twin of Japanese 〜ように!", [("모두 들을 수 있도록 크게 말해 주세요.", "mo-du deu-reul su it-tto-rok keu-ge ma-rae ju-se-yo.", "Please speak loudly so everyone can hear.", "みんなに聞こえるように大きく話してください")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'The more you practice, the easier it gets (練習すればするほど)': 연습___ 쉬워져요.", "options": ["할수록", "하다가", "하려면"], "answer": 0, "explain": "-(으)ㄹ수록 = 〜ば〜ほど (the more… the more…)."},
                            ],
                        },
                        {
                            "id": "t3-w2-d2",
                            "day_label": "Day 4",
                            "title": "Attitude, Pretense & Vivid Nuances (-는 척하다, -다시피, -다니, -나 마나, -듯이, -고자 하다)",
                            "textbook_ref": "Sejong 4 Ch 7–9 · Vitamin 3 Ch 4",
                            "est_minutes": 25,
                            "summary": "Completes 100% of your Xiaohongshu grammar chart with crisp Shin Kanzen Master precision.",
                            "grammar": [
                                _g("g-cheokhada", "V-는 척하다 / A-(으)ㄴ 척하다", "Nuance", "Pretend to…", "V-pres: -는 척 · V-past/Adj: -(으)ㄴ 척해요", "JP: 〜ふりをする · CN: 装作…", "Exact twin of Japanese 〜ふりをする.", [("모르는데 아는 척했어요.", "mo-reu-neun-de a-neun cheo-kae-sseo-yo.", "I didn't know, yet I pretended to know.", "知らないのに知っているふりをした")]),
                                _g("g-dasipi", "V-다시피", "Nuance", "As you know / As you see / Practically", "알다시피, 보시다시피, 듣다시피", "JP: ご存じの通り / 〜のように · CN: 正如…一样", "Classic presentation & essay opener.", [("아시다시피 다음 주는 휴가입니다.", "a-si-da-si-pi da-eum ju-neun hyu-ga-im-ni-da.", "As you know, next week is vacation.", "ご存じの通り来週は休暇です")]),
                                _g("g-dani", "A/V-다니(요)!", "Endings", "To think that…! (disbelief/surprise)", "Stem + 다니(요)!", "JP: 〜なんて！(驚き) · CN: 居然…！(惊讶)", "Expresses shock at newly heard news.", [("벌써 한국어를 그렇게 잘하다니 놀랐어요!", "beol-sseo han-gu-geo-reul geu-reo-ke ja-ra-da-ni nol-la-sseo-yo!", "I'm amazed you already speak Korean so well!", "もうそんなに上手だなんて驚いた！")]),
                                _g("g-namana", "V-나 마나", "Nuance", "Pointless whether you do it or not", "Verb stem + 나 마나예요", "JP: 〜ても無駄 / 言うまでもない · CN: 不管做不做都一样(白费)", "Often used as 보나 마나 ('obviously without even looking').", [("지금 출발해도 늦었으니까 가나 마나예요.", "ji-geum chul-ba-rae-do neu-jeo-sseu-ni-kka ga-na ma-na-ye-yo.", "It's already too late, so there's no point going.", "行っても行かなくても同じだ")]),
                                _g("g-deusi", "V-듯이", "Nuance", "As if / Just like", "Verb stem + 듯이", "JP: 〜のように / 〜みたいに · CN: 像…一样", "More vivid/literary than 처럼 (verbs only).", [("물 쓰듯이 돈을 쓰면 안 돼요.", "mul sseu-deu-si do-neul sseu-myeon an dwae-yo.", "You shouldn't spend money like water.", "水を使うようにお金を使ってはいけない")]),
                                _g("g-goja", "V-고자 하다 & V-기를 바라다", "Intention", "Intend to (formal) · Hope that (formal)", "V-고자 합니다 · V-기를 바랍니다", "JP: 〜ようとする / 〜ことを願う · CN: 打算…(书面) / 希望…", "Formal TOPIK II writing & speech closers.", [("모두 건강하시기를 바랍니다.", "mo-du geon-gang-ha-si-gi-reul ba-ram-ni-da.", "I hope everyone stays healthy.", "皆様のご健康をお祈りします")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'Obviously without even looking (見なくても分かる)': ___ 마나 재미있을 거예요.", "options": ["보나", "보다시피", "보는 척"], "answer": 0, "explain": "보나 마나 = without even needing to look."},
                            ],
                        },
                        {
                            "id": "t3-w2-d3",
                            "day_label": "Day 5",
                            "title": "TOPIK II Evaluation & Tendency (-기 마련이다, -(으)ㄹ 만하다, -는 편이다, -(으)ㄹ 텐데, -는 대로, -더라(고요), -던)",
                            "textbook_ref": "Sejong 4 Ch 10–12 · Vitamin 3 Ch 5–6",
                            "est_minutes": 25,
                            "summary": "The final 7 powerhouse intermediate patterns that show up in every TOPIK 3–4 reading & listening section.",
                            "grammar": [
                                _g("g-maryeon", "A/V-기 마련이다", "Nuance", "Be bound to / Naturally tends to", "Stem + 기 마련이에요 / 입니다", "JP: 〜ものだ / 〜がちだ · CN: 难免… / 必然…", "Used for universal human/natural truths in essays.", [("너무 완벽하게 하려고 하면 쉽게 지치기 마련입니다.", "neo-mu wan-byeo-ka-ge ha-ryeo-go ha-myeon swip-kke ji-chi-gi ma-ryeo-nim-ni-da.", "If you try to be too perfect, you're bound to burn out easily.", "完璧にしようとすると疲れがちです")]),
                                _g("g-manhada", "V-(으)ㄹ 만하다", "Evaluation", "Be worth V-ing", "Verb stem + (으)ㄹ 만해요", "JP: 〜する価値がある / 〜しがいがある · CN: 值得…", "Great for travel/food/movie reviews (가 볼 만해요 = worth visiting).", [("그 영화는 한 번쯤 볼 만해요.", "geu yeong-hwa-neun han beon-jjeum bol ma-nae-yo.", "That movie is worth watching at least once.", "一度は見る価値があります")]),
                                _g("g-pyeonida", "A-(으)ㄴ / V-는 편이다", "Evaluation", "Tend to be / On the … side", "Adj + (으)ㄴ 편이에요 · Verb + 는 편이에요", "JP: 〜な方だ · CN: 算是比较…的", "Softens descriptions politely — exact twin of JP 〜な方だ!", [("저는 매운 음식을 잘 먹는 편이에요.", "jeo-neun mae-un eum-si-geul jal meong-neun pyeo-ni-e-yo.", "I'm on the side of handling spicy food well.", "辛い食べ物はよく食べる方です")]),
                                _g("g-tende", "A/V-(으)ㄹ 텐데", "Guess", "It's probably… so… / Must be…", "Pres: -(으)ㄹ 텐데 · Past: -았/었을 텐데", "JP: 〜だろうから / 〜はずなのに · CN: 应该会…所以…", "Shows empathy or assumption leading into advice/concern.", [("많이 피곤할 텐데 좀 쉬세요.", "ma-ni pi-go-nal ten-de jom swi-se-yo.", "You must be really tired, so please get some rest.", "とても疲れているだろうから休んでください")]),
                                _g("g-neundaero", "V-는 대로 / N 대로", "Connectors", "As soon as V · Just as / According to", "V-는 대로 (as soon as / just as) · N 대로 (마음대로)", "JP: 〜次第 / 〜通りに · CN: 一…就… / 按照…", "Dual meaning: 도착하는 대로 (as soon as you arrive) & 들은 대로 (just as you heard).", [("도착하는 대로 전화해 주세요.", "do-cha-ka-neun dae-ro jeon-hwa-hae ju-se-yo.", "Please call me as soon as you arrive.", "到着次第電話してください")]),
                                _g("g-deoragoyo", "A/V-더라고요", "Endings", "I noticed/experienced firsthand that…", "Stem + 더라고요 (2nd/3rd person subjects!)", "JP: 〜でしたよ(直接見て・体験して) · CN: 我亲眼看到/亲身感受到…", "Super common in daily speech when recounting a trip or experience.", [("제주도 바다가 생각보다 훨씬 예쁘더라고요.", "je-ju-do ba-da-ga saeng-gak-ppo-da hwol-ssin ye-ppeu-deo-ra-go-yo.", "I saw that Jeju's ocean was way prettier than I expected!", "済州島の海は思ったよりずっと綺麗でしたよ")]),
                                _g("g-deon", "V-던 N / V-았/었던 N", "Modifiers", "Past habitual / unfinished modifier", "V-던 (used to / half-finished) · V-았/었던 (completed past memory)", "JP: 〜していた / 〜た(回想) · CN: 以前常…的 / 曾经…的", "Classic distinction: 마시던 커피 (coffee I was drinking, unfinished) vs 마신 커피 (coffee I drank).", [("어릴 때 자주 가던 빵집이 아직도 있어요.", "eo-ril ttae ja-ju ga-deon ppang-jji-bi a-jik-tto i-sseo-yo.", "The bakery I used to go to as a kid is still there.", "子供の頃よく通っていたパン屋がまだあります")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'That café is worth visiting (行く価値がある)': 그 카페는 가 볼 ___.", "options": ["만해요", "편이에요", "텐데요"], "answer": 0, "explain": "-(으)ㄹ 만하다 = worth doing (〜する価値がある)."},
                                {"q": "Translate 'the coffee I was drinking (unfinished)': 제가 마시___ 커피", "options": ["던", "는", "ㄹ"], "answer": 0, "explain": "-던 marks a past habitual or unfinished action → 마시던 커피."},
                            ],
                        },
                    ],
                },
            ],
        },
        # =========================================================
        # TOPIK 4 — 24 DISTINCT UPPER-INTERMEDIATE POINTS
        # =========================================================
        {
            "id": "topik4",
            "badge": "TOPIK 4",
            "title": "TOPIK 4 · Upper Intermediate (Sejong 5–6 / Vitamin 4)",
            "textbooks": "Sejong 5–6 · Vitamin Korean 4",
            "weeks": [
                {
                    "id": "t4-w1",
                    "title": "Time, Sequence, State & Cause Nuances",
                    "days": [
                        {
                            "id": "t4-w1-d1",
                            "day_label": "Unit 1",
                            "title": "Immediate Sequence & Simultaneous States (-자마자, -채로, -는 김에, -던 차에, -더니, -았/었더니)",
                            "textbook_ref": "Sejong 5 · Vitamin 4",
                            "est_minutes": 25,
                            "summary": "Precision time and observation connectors seen in every TOPIK 4 listening & reading text.",
                            "grammar": [
                                _g("g-jamaja", "V-자마자", "Time", "As soon as V1, V2 happens", "Verb stem + 자마자 (NO past tense!)", "JP: 〜た途端に / 〜するやいなや · CN: 一…就…", "Immediate transition from V1 to V2.", [("집에 도착하자마자 샤워했어요.", "ji-be do-cha-ka-ja-ma-ja sya-wo-hae-sseo-yo.", "As soon as I got home, I showered.", "家に着くやいなやシャワーを浴びた")]),
                                _g("g-chaero", "V-(으)ㄴ 채(로)", "Aspect", "While keeping the state of V (as is)", "V-(으)ㄴ 채로 (same subject)", "JP: 〜たまま · CN: 保持…的状态 / 穿着…", "Exact twin of Japanese 〜たまま!", [("안경을 쓴 채로 잠이 들었어요.", "an-gyeong-eul sseun chae-ro ja-mi deu-reo-sseo-yo.", "I fell asleep with my glasses still on.", "眼鏡をかけたまま眠ってしまった")]),
                                _g("g-neungime", "V-(으)ㄴ/는 김에", "Connectors", "While you're at it / Since you're already doing V", "V-는 김에 (ongoing/planned) · V-(으)ㄴ 김에 (completed)", "JP: 〜ついでに · CN: 顺便… / 趁着…", "Exact twin of Japanese 〜ついでに!", [("시내에 나간 김에 책도 샀어요.", "si-nae-e na-gan gi-me chaek-tto sa-sseo-yo.", "While I was out downtown, I bought a book too.", "街に出たついでに本も買った")]),
                                _g("g-deonchae", "V-던 차에 / V-(으)려던 차에", "Time", "Just when I was about to / in the middle of", "V-(으)려던 차에", "JP: 〜しようとしていたところに · CN: 正打算…的时候(刚好)", "Great for coincidences!", [("마침 전화하려던 차에 연락이 왔어요.", "ma-chim jeon-hwa-ha-ryeo-deon cha-e yeol-la-gi wa-sseo-yo.", "Just as I was about to call, you reached out!", "ちょうど電話しようとしていたところに連絡が来た")]),
                                _g("g-deoni", "A/V-더니 & -았/었더니", "Cause", "Observed past trend → change (-더니) · I did X → discovered Y (-았/었더니)", "2nd/3rd subj + 더니 · 1st subj + 았/었더니", "JP: 〜していたら(変化) / 〜してみたら · CN: 刚才还…结果… / 我试着…结果发现…", "Crucial TOPIK 4 distinction: -더니 = 3rd person; -았/었더니 = 1st person action leading to discovery.", [("아침에는 맑더니 오후에 비가 와요.", "a-chi-me-neun mak-tteo-ni o-hu-e bi-ga wa-yo.", "It was clear this morning, and now it's raining.", "朝は晴れていたのに午後は雨だ")]),
                                _g("g-eulkkabwa", "A/V-(으)ㄹ까 봐", "Cause", "Worried that… / Because I'm afraid that…", "A/V-(으)ㄹ까 봐 (서)", "JP: 〜するのではないかと心配して · CN: 担心… / 生怕…", "Extremely common in both speech and TOPIK II!", [("늦을까 봐 택시를 탔어요.", "neu-jeul-kka bwa taek-ssi-reul ta-sseo-yo.", "I took a taxi because I was worried I'd be late.", "遅れるかと思ってタクシーに乗った")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'I slept with the light on (電気をつけたまま)': 불을 켠 ___ 잤어요.", "options": ["채로", "김에", "자마자"], "answer": 0, "explain": "-(으)ㄴ 채로 = 〜たまま (keeping a state)."},
                            ],
                        },
                        {
                            "id": "t4-w1-d2",
                            "day_label": "Unit 2",
                            "title": "Futility, Habits, Emphasis & Scope (-아/어 봤자, -기 일쑤이다, -는 법이다, -조차, -마저, -치고)",
                            "textbook_ref": "Sejong 6 · Vitamin 4",
                            "est_minutes": 25,
                            "summary": "Express 'even if you try it's pointless', 'all too often', 'even (extreme)', and 'for a…'.",
                            "grammar": [
                                _g("g-bwatjja", "A/V-아/어 봤자", "Contrast", "Even if you try V, it's no use", "V-아/어 봤자 (소용없어요)", "JP: 〜してみたところで(無駄) · CN: 就算试着…也没用", "Pessimistic/realistic cousin of -아/어도.", [("지금 뛰어 봤자 기차를 못 타요.", "ji-geum ttwi-eo bwat-jja gi-cha-reul mot ta-yo.", "Even if we run now, we won't catch the train.", "今走ったところで電車に乗れない")]),
                                _g("g-ilssu", "V-기 일쑤이다", "Habits", "Be prone to / All too often (negative habit)", "Verb stem + 기 일쑤예요 / 입니다", "JP: 〜しがちだ / よく〜する(悪い癖) · CN: 动不动就… / 经常(不好)", "Always describes an undesirable recurring habit.", [("바쁘다 보면 약속을 잊어버리기 일쑤예요.", "ba-ppeu-da bo-myeon yak-sso-geul i-jeo-beo-ri-gi il-ssu-ye-yo.", "When I get busy, I all too often forget appointments.", "忙しいと約束を忘れがちです")]),
                                _g("g-beobida", "A/V-(으)ㄴ/는 법이다", "Nuance", "It is natural / In the nature of things that…", "V-는 법이다 · A-(으)ㄴ 법이다", "JP: 〜ものだ(当然の道理) · CN: 本来就是…的(常理)", "Close cousin of -기 마련이다; states a general life law.", [("노력하면 좋은 결과가 따르는 법이에요.", "no-ryeo-ka-myeon jo-eun gyeol-gwa-ga tta-reu-neun beo-bi-e-yo.", "If you put in effort, good results naturally follow.", "努力すれば良い結果がついてくるものだ")]),
                                _g("g-jocha", "N-조차", "Particles", "Even N (minimum expectation unmet!)", "Noun + 조차 (+ negative)", "JP: 〜さえ · CN: 连…都(不)", "Stronger than 도 — implies even the most basic thing failed.", [("너무 바빠서 물 마실 시간조차 없어요.", "neo-mu ba-ppa-seo mul ma-sil si-gan-jo-cha eop-sseo-yo.", "I'm so busy I don't even have time to drink water.", "水を飲む時間さえない")]),
                                _g("g-majeo", "N-마저", "Particles", "Even the last remaining N", "Noun + 마저", "JP: 〜まで(最後のものまで) · CN: 就连最后的…也", "Implies everything else is gone, and now even the final one too.", [("믿었던 친구마저 나를 떠났어요.", "mi-deot-tteon chin-gu-ma-jeo na-reul tteo-na-sseo-yo.", "Even the friend I trusted left me.", "信じていた友達まで私を離れた")]),
                                _g("g-chigo", "N-치고", "Particles", "For a N (considering it's N) · Every single N without exception", "N치고 (+ adj/neg)", "JP: 〜にしては / 〜ともあろうものが · CN: 作为…来说 / 凡是…没有不…", "Two classic uses: 겨울치고 따뜻해요 (warm for winter) & 공짜치고 좋다.", [("겨울 날씨치고는 꽤 따뜻하네요.", "gyeo-ul nal-ssi-chi-go-neun kkwae tta-tteu-ta-ne-yo.", "For winter weather, it's quite warm!", "冬の天気にしてはかなり暖かいですね")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'Even my name (名前さえ) he forgot': 제 이름___ 잊어버렸어요.", "options": ["조차", "치고", "밖에"], "answer": 0, "explain": "N-조차 = 〜さえ (even the most basic thing)."},
                            ],
                        },
                        {
                            "id": "t4-w1-d3",
                            "day_label": "Unit 3",
                            "title": "Nuanced Aspect & Deduction (-는 셈이다, -는 둥 마는 둥, -는 통에, -아/어 대다, -다간, -기에 앞서)",
                            "textbook_ref": "Sejong 6 · TOPIK II Reading",
                            "est_minutes": 25,
                            "summary": "Rich expressive idioms and formal transitions that push you past TOPIK 4.",
                            "grammar": [
                                _g("g-semida", "A/V-(으)ㄴ/는 셈이다", "Evaluation", "Practically / In effect / Amounts to", "V-(으)ㄴ/는 셈이에요", "JP: 〜ようなものだ / 〜計算になる · CN: 算是… / 相当于…", "Summarizes a situation loosely ('basically finished').", [("이 정도면 거의 다 끝난 셈이에요.", "i jeong-do-myeon geo-ui da kkeun-nan se-mi-e-yo.", "At this point, it's practically all finished.", "これくらいならほぼ終わったようなものだ")]),
                                _g("g-dungman", "V-(으)ㄴ/는 둥 마는 둥", "Nuance", "Half-heartedly / Barely doing V", "V-는 둥 마는 둥 하다", "JP: 〜するやらしないやら(いい加減に) · CN: 敷衍地… / 似做非做", "Describes careless or rushed action.", [("아침을 먹는 둥 마는 둥 하고 나갔어요.", "a-chi-meul meong-neun dung ma-neun dung ha-go na-ga-sseo-yo.", "I barely ate breakfast and rushed out.", "朝ご飯を食べるか食べないかで出かけた")]),
                                _g("g-neuntonge", "V-는 통에 / N 통에", "Cause", "Amid the commotion/chaos of… (neg result)", "V-는 통에", "JP: 〜騒ぎのせいで · CN: 在…混乱/吵闹中(导致)", "Always involves a chaotic, noisy, or hectic cause.", [("아이들이 떠드는 통에 집중을 못 했어요.", "a-i-deu-ri tteo-deu-neun tong-e jip-jjung-eul mo-tae-sseo-yo.", "Because the kids were making a racket, I couldn't focus.", "子供たちが騒ぐせいで集中できなかった")]),
                                _g("g-aodaeda", "V-아/어 대다", "Aspect", "Keep doing V excessively / nonstop", "Verb stem + 아/어 대요", "JP: 〜しまくる / やたらと〜する · CN: 没完没了地…", "Slightly exasperated tone for repeated intense actions.", [("밤새 기침을 해 대서 잠을 못 잤어요.", "bam-sae gi-chi-meul hae dae-seo ja-meul mot jja-sseo-yo.", "I kept coughing all night so I couldn't sleep.", "一晩中咳き込み続けて寝られなかった")]),
                                _g("g-dagan", "V-다간 (다가는)", "Condition", "If you keep doing V like this, [bad outcome]!", "Verb stem + 다간(는)", "JP: 〜していたら(悪い結果になる) · CN: 要是继续这样…的话(会出事)", "Warning pattern — always followed by a negative consequence.", [("계속 그렇게 무리하다간 쓰러질 거예요.", "gye-sok geu-reo-ke mu-ri-ha-da-gan sseu-reo-jil kkeo-ye-yo.", "If you keep pushing yourself like that, you'll collapse.", "そんなに無理をしていたら倒れますよ")]),
                                _g("g-gieapseo", "V-기에 앞서 / N에 앞서", "Connectors", "Prior to / Before (formal speech & essays)", "N에 앞서 · V-기에 앞서", "JP: 〜に先立って · CN: 在…之前(书面/演讲)", "Classic TOPIK II opening phrase.", [("발표를 시작하기에 앞서 감사 말씀을 드립니다.", "bal-pyo-reul si-ja-ka-gi-e ap-sseo gam-sa mal-sseu-meul deu-rim-ni-da.", "Before starting the presentation, I'd like to express my thanks.", "発表に先立ち感謝申し上げます")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'Before beginning the meeting (会議に先立ち)': 회의를 시작하___ 안내 말씀 드리겠습니다.", "options": ["기에 앞서", "는 통에", "는 셈이에요"], "answer": 0, "explain": "-기에 앞서 = 〜に先立って (formal 'prior to')."},
                            ],
                        },
                    ],
                },
            ],
        },
        # =========================================================
        # TOPIK 5–6 — 20 DISTINCT ADVANCED & EDITORIAL POINTS
        # =========================================================
        {
            "id": "topik56",
            "badge": "TOPIK 5–6",
            "title": "TOPIK 5–6 · Advanced & Academic Rhetoric",
            "textbooks": "Sejong 7–8 · TOPIK II High-Score",
            "weeks": [
                {
                    "id": "t56-w1",
                    "title": "Formal Essays, News & High-Level Concessions",
                    "days": [
                        {
                            "id": "t56-w1-d1",
                            "day_label": "Unit 1",
                            "title": "Academic Cause, Change & Concession (-(으)ㅁ에 따라, -(으)로 인하여, -(으)ㅁ에도 불구하고, -(으)ㄹ지언정, -(으)ㄹ 뿐더러, -느니 차라리)",
                            "textbook_ref": "TOPIK 5–6 Essay & Reading Core",
                            "est_minutes": 30,
                            "summary": "The high-scoring written structures that appear in every TOPIK 5–6 editorial and Q54 essay.",
                            "grammar": [
                                _g("g-mettara", "A/V-(으)ㅁ에 따라 / N에 따라", "Connectors", "In accordance with / As X changes, Y changes", "V-(으)ㅁ에 따라 · N에 따라", "JP: 〜に伴って / 〜に従って · CN: 随着… / 根据…", "Exact twin of Japanese 〜に伴って! Essential for TOPIK Q53 graph descriptions.", [("1인 가구가 증가함에 따라 소형 주택 수요가 늘고 있다.", "i-rin ga-gu-ga jeung-ga-ha-me tta-ra so-hyeong ju-taek su-yo-ga neul-go it-tta.", "As single-person households increase, demand for small housing is growing.", "単身世帯の増加に伴い小型住宅の需要が増えている")]),
                                _g("g-inhayeo", "N-(으)로 인하여 / 인해", "Cause", "Due to / Owing to (formal cause)", "Noun + (으)로 인해(서) / 인한 N", "JP: 〜によって / 〜により · CN: 由于… / 因…所致", "Formal news/essay equivalent of 때문에.", [("기후 변화로 인해 이상 기온 현상이 잦아지고 있다.", "gi-hu byeon-hwa-ro i-nae i-sang gi-on hyeon-sang-i ja-ja-ji-go it-tta.", "Due to climate change, abnormal temperature events are becoming frequent.", "気候変動により異常気温現象が頻発している")]),
                                _g("g-bulguhago", "A/V-(으)ㅁ에도 불구하고 / N에도 불구하고", "Contrast", "Notwithstanding / Despite (formal)", "V-(으)ㅁ에도 불구하고 · N에도 불구하고", "JP: 〜にもかかわらず · CN: 尽管…仍然…", "Formal written counterpart of -는데도.", [("어려운 여건에도 불구하고 프로젝트를 성공적으로 마쳤다.", "eo-ryeo-un yeo-kkeo-ne-do bul-gu-ha-go peu-ro-jek-teu-reul seong-gong-jeo-geu-ro ma-chyeot-tta.", "Despite difficult conditions, we completed the project successfully.", "厳しい条件にもかかわらず成功裏に終えた")]),
                                _g("g-jieonjeong", "A/V-(으)ㄹ지언정 / -(으)ㄹ망정", "Contrast", "Even if I were to X, I would never Y", "Stem + (으)ㄹ지언정", "JP: 〜ことはあっても(決して〜ない) · CN: 宁可…也绝不…", "Dramatic, resolute concession in formal essays.", [("실패할지언정 포기하지는 않겠다.", "sil-pae-hal-jji-eon-jeong po-gi-ha-ji-neun an-ket-tta.", "Even if I fail, I will never give up.", "失敗することはあっても諦めはしない")]),
                                _g("g-ppundeoreo", "A/V-(으)ㄹ 뿐더러", "Connectors", "Not only…, moreover… (formal)", "Stem + (으)ㄹ 뿐더러", "JP: 〜ばかりでなく · CN: 不仅…而且…(书面)", "Elevated sibling of -(으)ㄹ 뿐만 아니라.", [("이 정책은 비용이 적게 들 뿐더러 효과도 크다.", "i jeong-chae-geun bi-yong-i jeok-kke deul ppun-deo-reo hyo-kwa-do keu-da.", "This policy not only costs little, its effect is also large.", "費用が少ないばかりでなく効果も大きい")]),
                                _g("g-neuni", "V-느니 차라리 / V-(으)ㄹ 바에야", "Choice", "Rather than doing X, I'd sooner do Y", "V-느니 차라리 · V-(으)ㄹ 바에야", "JP: 〜するくらいならいっそ〜する · CN: 与其…不如干脆…", "Expresses strong preference against an undesirable option.", [("불평만 하느니 차라리 직접 해결하는 게 낫다.", "bul-pyeong-man ha-neu-ni cha-ra-ri jik-jjeop hae-gyeo-ra-neun ge nat-tta.", "Rather than just complaining, it's better to solve it yourself.", "文句ばかり言うくらいならいっそ自分で解決する方がましだ")]),
                            ],
                            "quiz": [
                                {"q": "TOPIK Q53 Graph phrase: 'As smartphone usage increased (増加に伴い)': 스마트폰 사용이 증가___.", "options": ["함에 따라", "할지언정", "하느니"], "answer": 0, "explain": "-(으)ㅁ에 따라 = 〜に伴って (as X changes, Y changes)."},
                            ],
                        },
                        {
                            "id": "t56-w1-d2",
                            "day_label": "Unit 2",
                            "title": "Advanced Rhetoric & Idiomatic Endings (-기 나름이다, -기 짝이 없다, -다 못해, -(으)ㄹ 따름이다, -(으)ㄹ 나위 없다, -기에 망정이지, -는 족족)",
                            "textbook_ref": "TOPIK 5–6 High-Score Mastery",
                            "est_minutes": 30,
                            "summary": "Master-level idioms that distinguish TOPIK 6 readers and writers.",
                            "grammar": [
                                _g("g-nareum", "V-기 나름이다 / N 나름이다", "Nuance", "Depends entirely on how one does V", "V-기 나름이에요 / 입니다", "JP: 〜次第だ · CN: 全看怎么… / 取决于…", "Classic proverb-like structure: 생각하기 나름이다 (it depends on how you think).", [("인생은 마음먹기 나름이라고 합니다.", "in-saeng-eun ma-eum-meok-kki na-reu-mi-ra-go ham-ni-da.", "They say life depends on how you set your mind.", "人生は心の持ちよう次第だと言います")]),
                                _g("g-jjagieopda", "A-기 짝이 없다", "Evaluation", "Exceedingly / Beyond words (Adj)", "Adjective stem + 기 짝이 없다", "JP: この上なく〜だ / 極めて〜だ · CN: 无比… / 极其…", "Emphatic literary/formal intensifier (고맙기 짝이 없다, 어이없기 짝이 없다).", [("그의 무책임한 태도는 실망스럽기 짝이 없다.", "geu-e mu-chae-gi-man tae-do-neun sil-mang-sseu-reop-kki jja-gi eop-tta.", "His irresponsible attitude is utterly disappointing.", "無責任な態度はこの上なく失望させられる")]),
                                _g("g-damotae", "A/V-다 못해", "Cause", "Unable to bear/hold back X any longer, ended up Y", "Stem + 다 못해", "JP: 〜しきれずに / 〜のあまり · CN: 实在忍受不了…以至于…", "Shows an emotion or action reaching its breaking point.", [("기다리다 못해 먼저 출발했어요.", "gi-da-ri-da mo-tae meon-jeo chul-ba-rae-sseo-yo.", "Unable to wait any longer, I left first.", "待ちきれずに先に出発しました")]),
                                _g("g-ttareum", "A/V-(으)ㄹ 따름이다", "Endings", "Can only / Merely / Nothing more than (formal)", "Stem + (으)ㄹ 따름입니다", "JP: 〜ばかりだ / 〜のみである · CN: 只是…而已(书面)", "Humble, formal ending (감사할 따름입니다 = I can only be grateful).", [("도움을 주신 분들께 감사할 따름입니다.", "do-u-meul ju-sin bun-deul-kke gam-sa-hal tta-reu-mim-ni-da.", "I am simply grateful to everyone who helped.", "助けてくださった方々に感謝するばかりです")]),
                                _g("g-nawi", "V-(으)ㄹ 나위 없다", "Evaluation", "Could not be better / Leaves nothing to be desired", "더할 나위 없다 / 말할 나위 없다", "JP: この上ない / 言うまでもない · CN: 无可挑剔 / 不言而喻", "Set idioms: 더할 나위 없이 좋다 (couldn't be better), 말할 나위 없다 (needless to say).", [("여행하기에 더할 나위 없이 좋은 날씨다.", "yeo-haeng-ha-gi-e deo-hal na-wi eop-ssi jo-eun nal-ssi-da.", "It's weather that couldn't be better for traveling.", "旅行するのにこの上なく良い天気だ")]),
                                _g("g-mangjeong", "A/V-기에 망정이지", "Nuance", "Thankfully X happened, otherwise [disaster]!", "Past/Pres + 기에 망정이지 (그렇지 않았으면…)", "JP: 〜だったからよかったものの · CN: 幸亏…不然就糟了", "Expresses huge relief at narrowly avoiding a bad outcome.", [("일찍 출발했기에 망정이지 하마터면 놓칠 뻔했어요.", "il-jjik chul-ba-raet-kki-e mang-jeong-i-ji ha-ma-teo-myeon no-chil ppeo-nae-sseo-yo.", "Good thing we left early, otherwise we would've missed it!", "早く出発したからよかったものの危うく乗り遅れるところだった")]),
                                _g("g-jokjok", "V-는 족족", "Time", "Every single time without fail (as soon as each one)", "Verb stem + 는 족족", "JP: 〜するそばから / 〜するたびに全部 · CN: 每…一个就…一个", "Vivid repetition: 버는 족족 쓰다 (spend money as fast as you earn it).", [("새 단어를 외우는 족족 까먹는 것 같아요.", "sae da-neo-reul oe-u-neun jok-jjok kka-meong-neun geot ga-ta-yo.", "It feels like I forget new words as fast as I memorize them.", "新しい単語を覚えるそばから忘れる気がします")]),
                            ],
                            "quiz": [
                                {"q": "Translate 'It depends on how you use it (使い方次第だ)': 사용하기 ___.", "options": ["나름이에요", "짝이 없어요", "망정이지요"], "answer": 0, "explain": "-기 나름이다 = 〜次第だ (depends on how one does it)."},
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
