from __future__ import annotations

READINGS_DATA = [
    {
        "id": "r-t2-marriage",
        "level": "topik2",
        "badge": "TOPIK 2",
        "title_ko": "결혼하지 않아요",
        "title_en": "Not Getting Married (From Your Screenshot)",
        "source_tag": "Screenshot Feature · Sejong 2–3",
        "sentences": [
            {
                "full_ko": "미래에 결혼하지 않아요. 인생은 부부가 함께하는 것이 아니에요.",
                "chunks": [
                    {"ko": "미래에", "romaja": "mi-rae-e", "en": "in the future", "jp_cn": "未来(みらい)", "tone": "c1"},
                    {"ko": "결혼하지 않아요.", "romaja": "gyeol-ho-na-ji a-na-yo.", "en": "won't marry", "jp_cn": "結婚しない", "tone": "c2"},
                    {"ko": "인생은", "romaja": "in-saeng-eun", "en": "life (topic)", "jp_cn": "人生は", "tone": "c3"},
                    {"ko": "부부가", "romaja": "bu-bu-ga", "en": "a couple", "jp_cn": "夫婦が", "tone": "c4"},
                    {"ko": "함께하는 것이", "romaja": "ham-kke-ha-neun geo-si", "en": "being together", "jp_cn": "一緒にすること", "tone": "c1"},
                    {"ko": "아니에요.", "romaja": "a-ni-e-yo.", "en": "is not", "jp_cn": "ではない", "tone": "c2"},
                ],
            },
            {
                "full_ko": "나에게 자유를 더 선호해. 스스로를 존중하고, 여행하며, 일하고, 공부를 하고 싶어.",
                "chunks": [
                    {"ko": "나에게", "romaja": "na-e-ge", "en": "for me", "jp_cn": "私には", "tone": "c1"},
                    {"ko": "자유를 더 선호해.", "romaja": "ja-yu-reul deo seon-ho-hae.", "en": "prefer freedom more", "jp_cn": "自由を選好(好む)", "tone": "c2"},
                    {"ko": "스스로를", "romaja": "seu-seu-ro-reul", "en": "myself", "jp_cn": "自分自身を", "tone": "c3"},
                    {"ko": "존중하고,", "romaja": "jon-jung-ha-go,", "en": "respect, and", "jp_cn": "尊重して", "tone": "c4"},
                    {"ko": "여행하며,", "romaja": "yeo-haeng-ha-myeo,", "en": "travel, and", "jp_cn": "旅行しながら", "tone": "c1"},
                    {"ko": "일하고,", "romaja": "i-ra-go,", "en": "work, and", "jp_cn": "働いて", "tone": "c2"},
                    {"ko": "공부를 하고 싶어.", "romaja": "gong-bu-reul ha-go si-peo.", "en": "want to study", "jp_cn": "勉強したい", "tone": "c3"},
                ],
            },
            {
                "full_ko": "나는 아무것도 걱정하지 않고, 일에 신경 쓰지 않아. 아무도 나에게 기대하지 않아.",
                "chunks": [
                    {"ko": "나는 아무것도", "romaja": "na-neun a-mu-geot-tto", "en": "I nothing", "jp_cn": "私は何も", "tone": "c1"},
                    {"ko": "걱정하지 않고,", "romaja": "geok-jjeong-ha-ji an-ko,", "en": "don't worry, and", "jp_cn": "心配せず", "tone": "c2"},
                    {"ko": "일에 신경 쓰지 않아.", "romaja": "i-re sin-gyeong sseu-ji a-na.", "en": "don't stress over things", "jp_cn": "気にしない", "tone": "c3"},
                    {"ko": "아무도", "romaja": "a-mu-do", "en": "nobody", "jp_cn": "誰も", "tone": "c4"},
                    {"ko": "나에게 기대하지 않아.", "romaja": "na-e-ge gi-dae-ha-ji a-na.", "en": "expects of me", "jp_cn": "期待しない", "tone": "c1"},
                ],
            },
            {
                "full_ko": "나는 또한 만족할 때까지 기다려. 나는 혼자서 단순함과 행복을 느끼는 것을 좋아해.",
                "chunks": [
                    {"ko": "나는 또한", "romaja": "na-neun tto-han", "en": "I also", "jp_cn": "私もまた", "tone": "c2"},
                    {"ko": "만족할 때까지", "romaja": "man-jo-kal ttae-kka-ji", "en": "until satisfied", "jp_cn": "満足するまで", "tone": "c3"},
                    {"ko": "기다려.", "romaja": "gi-da-ryeo.", "en": "wait", "jp_cn": "待つ", "tone": "c4"},
                    {"ko": "혼자서", "romaja": "hon-ja-seo", "en": "alone", "jp_cn": "一人で", "tone": "c1"},
                    {"ko": "단순함과 행복을", "romaja": "dan-su-nam-gwa haeng-bo-geul", "en": "simplicity & happiness", "jp_cn": "単純さと幸福を", "tone": "c2"},
                    {"ko": "느끼는 것을 좋아해.", "romaja": "neu-kki-neun geo-seul jo-a-hae.", "en": "like feeling", "jp_cn": "感じるのが好き", "tone": "c3"},
                ],
            },
            {
                "full_ko": "모든 사람은 자신의 선택을 하기를 원하고, 나의 길을 포함하지 않는 사람을 선택해.",
                "chunks": [
                    {"ko": "모든 사람은", "romaja": "mo-deun sa-ra-meun", "en": "everyone", "jp_cn": "すべての人は", "tone": "c1"},
                    {"ko": "자신의 선택을", "romaja": "ja-si-ne seon-tae-geul", "en": "their own choice", "jp_cn": "自身の選択を", "tone": "c2"},
                    {"ko": "하기를 원하고,", "romaja": "ha-gi-reul wo-na-go,", "en": "wants to make, and", "jp_cn": "することを望み", "tone": "c3"},
                    {"ko": "나의 길을", "romaja": "na-e gi-reul", "en": "my path", "jp_cn": "私の道を", "tone": "c4"},
                    {"ko": "포함하지 않는", "romaja": "po-ha-ma-ji an-neun", "en": "not including", "jp_cn": "包含しない", "tone": "c1"},
                    {"ko": "사람을 선택해.", "romaja": "sa-ra-meul seon-tae-kae.", "en": "chooses people", "jp_cn": "人を選ぶ", "tone": "c2"},
                ],
            },
        ],
        "full_translation_en": "I don't plan to get married in the future. Life isn't just about a couple being together. I prefer freedom; I want to respect myself, travel, work, and study. I don't worry about anything or stress over things, and nobody puts expectations on me. I also wait until I'm satisfied. I love feeling simplicity and happiness on my own. Everyone wants to make their own choices, and they choose people who don't overlap with my path.",
        "full_translation_zh": "我未来不想结婚。人生不只是夫妻两个人在一起的事情。我更喜欢自由，想尊重自己、旅行、工作和学习。我不想担心任何事，也不放在心上，也没有人对我有所期待。我也会耐心等到满足为止。我喜欢独自感受简单和幸福。每个人都希望做出自己的选择，而选择不包含我的道路的人。",
        "key_notes": [
            "Notice how many free Hanja/JP cognates appear: 미래(未来), 결혼(結婚), 인생(人生), 부부(夫婦), 자유(自由), 존중(尊重), 기대(期待), 만족(満足), 단순(単純), 행복(幸福), 선택(選択), 포함(包含)!",
            "Grammar spotted: -지 않다 (negation), -는 것 (nominalizer, like JP 〜こと), -(으)ㄹ 때까지 (until 〜まで), -기를 원하다 (want to).",
        ],
    },
    {
        "id": "r-t1-cafe",
        "level": "topik1",
        "badge": "TOPIK 1",
        "title_ko": "조용한 카페에서 공부해요",
        "title_en": "Studying at a Quiet Café",
        "source_tag": "Sejong 1–2 · Vitamin 1",
        "sentences": [
            {
                "full_ko": "주말에는 보통 집 근처에 있는 조용한 카페에 가요.",
                "chunks": [
                    {"ko": "주말에는", "romaja": "ju-ma-re-neun", "en": "on weekends", "jp_cn": "週末には", "tone": "c1"},
                    {"ko": "보통", "romaja": "bo-tong", "en": "usually (90%)", "jp_cn": "普通・たいてい", "tone": "c2"},
                    {"ko": "집 근처에 있는", "romaja": "jip geun-cheo-e in-neun", "en": "near my home", "jp_cn": "家の近所にある", "tone": "c3"},
                    {"ko": "조용한 카페에 가요.", "romaja": "jo-yong-han ka-pe-e ga-yo.", "en": "go to a quiet café", "jp_cn": "静かなカフェへ行く", "tone": "c4"},
                ],
            },
            {
                "full_ko": "따뜻한 라떼를 한 잔 시키고 창가 자리에 앉아요.",
                "chunks": [
                    {"ko": "따뜻한 라떼를", "romaja": "tta-tteu-tan la-tte-reul", "en": "a warm latte", "jp_cn": "温かいラテを", "tone": "c1"},
                    {"ko": "한 잔 시키고", "romaja": "han jan si-ki-go", "en": "order one cup and", "jp_cn": "一杯注文して", "tone": "c2"},
                    {"ko": "창가 자리에", "romaja": "chang-kka ja-ri-e", "en": "at a window seat", "jp_cn": "窓際の席に", "tone": "c3"},
                    {"ko": "앉아요.", "romaja": "an-ja-yo.", "en": "sit down", "jp_cn": "座る", "tone": "c4"},
                ],
            },
            {
                "full_ko": "그곳에서 안키로 단어를 복습하고 짧은 글을 두 편 읽어요.",
                "chunks": [
                    {"ko": "그곳에서", "romaja": "geu-go-se-seo", "en": "there (at that place)", "jp_cn": "そこで", "tone": "c1"},
                    {"ko": "안키로", "romaja": "an-ki-ro", "en": "with Anki", "jp_cn": "Ankiで", "tone": "c2"},
                    {"ko": "단어를 복습하고", "romaja": "da-neo-reul bok-sseu-pa-go", "en": "review vocab and", "jp_cn": "単語を復習して", "tone": "c3"},
                    {"ko": "짧은 글을 두 편 읽어요.", "romaja": "jjal-beun geu-reul du pyeon il-geo-yo.", "en": "read 2 short texts", "jp_cn": "短い文を2編読む", "tone": "c4"},
                ],
            },
            {
                "full_ko": "집보다 카페에서 공부하면 집중이 더 잘 돼요.",
                "chunks": [
                    {"ko": "집보다", "romaja": "jip-ppo-da", "en": "than at home", "jp_cn": "家より", "tone": "c1"},
                    {"ko": "카페에서 공부하면", "romaja": "ka-pe-e-seo gong-bu-ha-myeon", "en": "if I study at a café", "jp_cn": "カフェで勉強すると", "tone": "c2"},
                    {"ko": "집중이", "romaja": "jip-jjung-i", "en": "concentration", "jp_cn": "集中が", "tone": "c3"},
                    {"ko": "더 잘 돼요.", "romaja": "deo jal dwae-yo.", "en": "works even better", "jp_cn": "もっとうまくいく", "tone": "c4"},
                ],
            },
        ],
        "full_translation_en": "On weekends, I usually go to a quiet café near my house. I order a warm latte and sit by the window. There, I review vocabulary with Anki and read two short passages. When I study at a café rather than home, I can concentrate much better.",
        "full_translation_zh": "周末我通常会去家附近的安静咖啡馆。点一杯热拿铁，坐在窗边的位置。在那里用Anki复习单词，再读两篇短文。比起在家里，在咖啡馆学习更能集中注意力。",
        "key_notes": [
            "Notice the particle contrast: 카페**에** 가요 (destination = に) vs 카페**에서** 공부하면 (action location = で).",
            "Sound change practice: 복습하고 → [복쓰파고] (aspiration ㅂ+ㅎ → ㅍ), 잘 돼요 → [잘 돼요].",
        ],
    },
    {
        "id": "r-t2-subway",
        "level": "topik2",
        "badge": "TOPIK 2",
        "title_ko": "서울 지하철은 정말 편리해요",
        "title_en": "The Seoul Subway Is Really Convenient",
        "source_tag": "Sejong 3 · Vitamin 2",
        "sentences": [
            {
                "full_ko": "서울에 여행 갔을 때 지하철을 자주 탔어요.",
                "chunks": [
                    {"ko": "서울에 여행 갔을 때", "romaja": "seo-u-re yeo-haeng ga-sseul ttae", "en": "when I traveled to Seoul", "jp_cn": "ソウルへ旅行に行った時", "tone": "c1"},
                    {"ko": "지하철을", "romaja": "ji-ha-cheo-reul", "en": "the subway", "jp_cn": "地下鉄を", "tone": "c2"},
                    {"ko": "자주 탔어요.", "romaja": "ja-ju ta-sseo-yo.", "en": "rode often (70%)", "jp_cn": "よく乗った", "tone": "c3"},
                ],
            },
            {
                "full_ko": "처음에는 노선이 복잡해 보여서 길을 잃을 것 같았어요.",
                "chunks": [
                    {"ko": "처음에는", "romaja": "cheo-eu-me-neun", "en": "at first", "jp_cn": "最初は", "tone": "c1"},
                    {"ko": "노선이 복잡해 보여서", "romaja": "no-seo-ni bok-jja-pae bo-yeo-seo", "en": "lines looked complex so", "jp_cn": "路線が複雑に見えて", "tone": "c2"},
                    {"ko": "길을 잃을 것 같았어요.", "romaja": "gi-reul i-reul kkeot ga-ta-sseo-yo.", "en": "felt like I'd get lost", "jp_cn": "道に迷いそうだった", "tone": "c3"},
                ],
            },
            {
                "full_ko": "하지만 역마다 색깔과 번호가 잘 표시되어 있어서 금방 익숙해지게 됐어요.",
                "chunks": [
                    {"ko": "하지만", "romaja": "ha-ji-man", "en": "however", "jp_cn": "しかし", "tone": "c4"},
                    {"ko": "역마다 색깔과 번호가", "romaja": "yeong-ma-da saek-kkal-gwa beo-no-ga", "en": "colors & numbers at each station", "jp_cn": "駅ごとに色と番号が", "tone": "c1"},
                    {"ko": "잘 표시되어 있어서", "romaja": "jal pyo-si-doe-eo i-sseo-seo", "en": "were clearly displayed so", "jp_cn": "よく表示されていて", "tone": "c2"},
                    {"ko": "금방 익숙해지게 됐어요.", "romaja": "geum-bang ik-ssu-kae-ji-ge dwae-sseo-yo.", "en": "I quickly got used to it", "jp_cn": "すぐ慣れるようになった", "tone": "c3"},
                ],
            },
            {
                "full_ko": "교통카드 하나로 버스도 환승할 수 있으니까 꼭 이용해 보세요!",
                "chunks": [
                    {"ko": "교통카드 하나로", "romaja": "gyo-tong-ka-deu ha-na-ro", "en": "with one transit card", "jp_cn": "交通カード1枚で", "tone": "c1"},
                    {"ko": "버스도 환승할 수 있으니까", "romaja": "beo-sseu-do hwan-seung-hal su i-sseu-ni-kka", "en": "since you can transfer to buses too", "jp_cn": "バスにも乗り換えできるから", "tone": "c2"},
                    {"ko": "꼭 이용해 보세요!", "romaja": "kkok i-yong-hae bo-se-yo!", "en": "definitely try using it!", "jp_cn": "ぜひ利用してみてください！", "tone": "c3"},
                ],
            },
        ],
        "full_translation_en": "When I traveled to Seoul, I rode the subway often. At first, the lines looked complicated so I thought I'd get lost. However, colors and numbers are clearly marked at every station, so I quickly got used to it. Since you can even transfer to buses with a single transit card, definitely give it a try!",
        "full_translation_zh": "去首尔旅行的时候我经常坐地铁。一开始路线看起来很复杂，感觉会迷路。不过每个车站的颜色和编号都标示得很清楚，所以我很快就习惯了。用一张交通卡还能换乘公交车，一定要试试看！",
        "key_notes": [
            "Sejong 3 grammar in action: -(으)ㄹ 것 같다 (thought I'd...), -게 됐어요 (came to get used to), -(으)니까 + -아/어 보세요 (since..., please try!).",
            "Sino-Korean speed-reading: 지하철(地下鉄), 노선(路線), 복잡(複雑), 번호(番号), 표시(表示), 교통(交通), 환승(換乗), 이용(利用).",
        ],
    },
    {
        "id": "r-t2-solo-travel",
        "level": "topik2",
        "badge": "TOPIK 2",
        "title_ko": "혼자 여행하는 이유",
        "title_en": "Why I Travel Solo",
        "source_tag": "Sejong 3 Midpoint · Reading Drill",
        "sentences": [
            {
                "full_ko": "예전에는 친구와 같이 여행하곤 했는데, 요즘은 혼자 떠나는 여행이 더 좋아요.",
                "chunks": [
                    {"ko": "예전에는", "romaja": "ye-jeo-ne-neun", "en": "in the past", "jp_cn": "以前は", "tone": "c1"},
                    {"ko": "친구와 같이 여행하곤 했는데,", "romaja": "chin-gu-wa ga-chi yeo-haeng-ha-gon haen-neun-de,", "en": "used to travel with friends, but", "jp_cn": "友達とよく旅行したものだが", "tone": "c2"},
                    {"ko": "요즘은 혼자 떠나는 여행이", "romaja": "yo-jeu-meun hon-ja tteo-na-neun yeo-haeng-i", "en": "these days, traveling solo", "jp_cn": "最近は一人で発つ旅が", "tone": "c3"},
                    {"ko": "더 좋아요.", "romaja": "deo jo-a-yo.", "en": "is even better", "jp_cn": "もっと好きです", "tone": "c4"},
                ],
            },
            {
                "full_ko": "혼자 가면 일정을 내 마음대로 바꿀 수 있거든요.",
                "chunks": [
                    {"ko": "혼자 가면", "romaja": "hon-ja ga-myeon", "en": "if I go alone", "jp_cn": "一人で行けば", "tone": "c1"},
                    {"ko": "일정을", "romaja": "il-jjeong-eul", "en": "the schedule", "jp_cn": "日程を", "tone": "c2"},
                    {"ko": "내 마음대로", "romaja": "nae ma-eum-dae-ro", "en": "however I like", "jp_cn": "思い通りに", "tone": "c3"},
                    {"ko": "바꿀 수 있거든요.", "romaja": "ba-kkul su it-kkeo-deu-nyo.", "en": "because I can change (you see)", "jp_cn": "変えられるんですよ", "tone": "c4"},
                ],
            },
            {
                "full_ko": "길을 걷다가 예쁜 서점을 발견하면 들어가서 한 시간 동안 구경하기도 해요.",
                "chunks": [
                    {"ko": "길을 걷다가", "romaja": "gi-reul geot-tta-ga", "en": "while walking down the street", "jp_cn": "道を歩いていて", "tone": "c1"},
                    {"ko": "예쁜 서점을 발견하면", "romaja": "ye-ppeun seo-jeo-meul bal-gyeo-na-myeon", "en": "if I spot a pretty bookstore", "jp_cn": "素敵な書店を発見したら", "tone": "c2"},
                    {"ko": "들어가서", "romaja": "deu-reo-ga-seo", "en": "go inside and", "jp_cn": "入って", "tone": "c3"},
                    {"ko": "한 시간 동안 구경하기도 해요.", "romaja": "han si-gan dong-an gu-gyeong-ha-gi-do hae-yo.", "en": "sometimes browse for an hour", "jp_cn": "1時間見物したりもする", "tone": "c4"},
                ],
            },
        ],
        "full_translation_en": "In the past I used to travel with friends, but these days I prefer traveling solo. You see, when I go alone, I can change my schedule however I like. If I spot a pretty bookstore while walking down the street, I sometimes go inside and browse for an hour.",
        "full_translation_zh": "以前我常和朋友一起旅行，但最近更喜欢独自出发的旅行。因为一个人去的话可以随心所欲地更改日程嘛。在路上走着走着发现一家漂亮的书店，有时也会进去逛上一个小时。",
        "key_notes": [
            "3 Sejong 3 stars in 3 sentences: -곤 했다 (used to), -거든요 (you see, it's because...), -기도 해요 (also sometimes do).",
            "Watch the pronunciation of 일정 → [일쩡] (tensification) and 걷다가 → [걷따가].",
        ],
    },
    {
        "id": "r-t3-sleep",
        "level": "topik34",
        "badge": "TOPIK 3–4",
        "title_ko": "잠이 부족한 현대인",
        "title_en": "Sleep-Deprived Modern People",
        "source_tag": "TOPIK II Reading Style · Vitamin 3",
        "sentences": [
            {
                "full_ko": "요즘 스마트폰을 보느라고 늦게 자는 사람이 점점 늘고 있습니다.",
                "chunks": [
                    {"ko": "요즘", "romaja": "yo-jeum", "en": "these days", "jp_cn": "最近", "tone": "c1"},
                    {"ko": "스마트폰을 보느라고", "romaja": "seu-ma-teu-po-neul bo-neu-ra-go", "en": "because of watching smartphones", "jp_cn": "スマホを見るのに夢中で", "tone": "c2"},
                    {"ko": "늦게 자는 사람이", "romaja": "neut-kke ja-neun sa-ra-mi", "en": "people who sleep late", "jp_cn": "遅く寝る人が", "tone": "c3"},
                    {"ko": "점점 늘고 있습니다.", "romaja": "jeom-jeom neul-go i-sseum-ni-da.", "en": "are gradually increasing", "jp_cn": "ますます増えている", "tone": "c4"},
                ],
            },
            {
                "full_ko": "잠이 부족하면 낮에 집중력이 떨어질 뿐만 아니라 건강에도 안 좋은 영향을 미칩니다.",
                "chunks": [
                    {"ko": "잠이 부족하면", "romaja": "ja-mi bu-jo-ka-myeon", "en": "if sleep is lacking", "jp_cn": "睡眠が不足すると", "tone": "c1"},
                    {"ko": "낮에 집중력이", "romaja": "na-je jip-jjung-nyeo-gi", "en": "daytime focus", "jp_cn": "昼間の集中力が", "tone": "c2"},
                    {"ko": "떨어질 뿐만 아니라", "romaja": "tteo-reo-jil ppun-man a-ni-ra", "en": "not only drops, but also", "jp_cn": "落ちるだけでなく", "tone": "c3"},
                    {"ko": "건강에도 안 좋은 영향을 미칩니다.", "romaja": "geon-gang-e-do an jo-eun yeong-hyang-eul mi-chim-ni-da.", "en": "negatively affects health too", "jp_cn": "健康にも悪い影響を与える", "tone": "c4"},
                ],
            },
            {
                "full_ko": "따라서 자기 한 시간 전에는 화면을 끄고 조용히 책을 읽는 습관을 들이는 것이 좋습니다.",
                "chunks": [
                    {"ko": "따라서", "romaja": "tta-ra-seo", "en": "therefore (formal)", "jp_cn": "したがって", "tone": "c1"},
                    {"ko": "자기 한 시간 전에는", "romaja": "ja-gi han si-gan jeo-ne-neun", "en": "one hour before bed", "jp_cn": "寝る1時間前には", "tone": "c2"},
                    {"ko": "화면을 끄고", "romaja": "hwa-myeo-neul kkeu-go", "en": "turn off screens and", "jp_cn": "画面を消して", "tone": "c3"},
                    {"ko": "습관을 들이는 것이 좋습니다.", "romaja": "seup-kkwa-neul deu-ri-neun geo-si jo-sseum-ni-da.", "en": "it is good to build the habit", "jp_cn": "習慣をつけるのがよい", "tone": "c4"},
                ],
            },
        ],
        "full_translation_en": "These days, more and more people sleep late because they are busy looking at their smartphones. When sleep is lacking, not only does daytime concentration drop, it also negatively impacts health. Therefore, it is good to build a habit of turning off screens an hour before bed and quietly reading a book.",
        "full_translation_zh": "最近因为看智能手机而晚睡的人越来越多。睡眠不足不仅会导致白天注意力下降，还会对健康产生不良影响。因此，最好养成睡前一小时关闭屏幕、安静看书的习惯。",
        "key_notes": [
            "Classic TOPIK II essay collocation: 영향을 미치다 (影響を与える = to have an influence on) and 습관을 들이다 (習慣をつける = to form a habit).",
            "Grammar spotted: -느라고 (busy doing → neg result), -(으)ㄹ 뿐만 아니라 (not only... but also), 따라서 (therefore, formal).",
        ],
    },
    {
        "id": "r-t3-habits",
        "level": "topik34",
        "badge": "TOPIK 3–4",
        "title_ko": "작은 습관이 만드는 변화",
        "title_en": "Changes Made by Small Habits",
        "source_tag": "TOPIK II Essay · Motivation",
        "sentences": [
            {
                "full_ko": "외국어를 배울 때 처음부터 너무 완벽하게 하려고 하면 쉽게 지치기 마련입니다.",
                "chunks": [
                    {"ko": "외국어를 배울 때", "romaja": "oe-gu-geo-reul bae-ul ttae", "en": "when learning a foreign language", "jp_cn": "外国語を学ぶ時", "tone": "c1"},
                    {"ko": "처음부터 너무 완벽하게", "romaja": "cheo-eum-bu-teo neo-mu wan-byeo-ka-ge", "en": "too perfectly from the start", "jp_cn": "最初から完璧に", "tone": "c2"},
                    {"ko": "하려고 하면", "romaja": "ha-ryeo-go ha-myeon", "en": "if you try to do", "jp_cn": "しようとすると", "tone": "c3"},
                    {"ko": "쉽게 지치기 마련입니다.", "romaja": "swip-kke ji-chi-gi ma-ryeo-nim-ni-da.", "en": "you're bound to burn out easily", "jp_cn": "すぐ疲れがちです", "tone": "c4"},
                ],
            },
            {
                "full_ko": "그 대신 하루에 한두 쪽씩 꾸준히 읽다 보면 어느새 실력이 크게 늘어 있을 것입니다.",
                "chunks": [
                    {"ko": "그 대신", "romaja": "geu dae-sin", "en": "instead", "jp_cn": "その代わり", "tone": "c1"},
                    {"ko": "하루에 한두 쪽씩", "romaja": "ha-ru-e han-du jjok-ssik", "en": "1–2 pages a day", "jp_cn": "1日1〜2ページずつ", "tone": "c2"},
                    {"ko": "꾸준히 읽다 보면", "romaja": "kku-ju-ni ik-tta bo-myeon", "en": "if you keep reading steadily", "jp_cn": "コツコツ読み続けるうちに", "tone": "c3"},
                    {"ko": "어느새 실력이 크게 늘어 있을 것입니다.", "romaja": "eo-neu-sae sil-lyeo-gi keu-ge neu-reo i-sseul kkeo-sim-ni-da.", "en": "before you know it, your skill will have grown", "jp_cn": "いつの間にか実力が大きく伸びているでしょう", "tone": "c4"},
                ],
            },
        ],
        "full_translation_en": "When learning a foreign language, if you try to do everything too perfectly from the start, you're bound to burn out easily. Instead, if you steadily read one or two pages a day, before you know it your skills will have grown tremendously.",
        "full_translation_zh": "学习外语时，如果一开始就想做到太完美，往往很容易感到疲惫。相反，如果每天坚持读一两页，不知不觉中你的实力就会大幅提升。",
        "key_notes": [
            "Literally the Soumatome philosophy in Korean! Notice 하루에 한두 쪽씩 (1–2 pages per day) + -다 보면 (as you keep doing...).",
            "Sino-Korean speed-reading: 외국어(外国語), 완벽(完璧), 대신(代身/代わり), 실력(実力).",
        ],
    },
]
