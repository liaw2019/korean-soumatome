from __future__ import annotations


def _c(ko: str, romaja: str, en: str, jp_cn: str, tone: str) -> dict:
    return {"ko": ko, "romaja": romaja, "en": en, "jp_cn": jp_cn, "tone": tone}


READINGS_DATA = [
    # ---------------- TOPIK 1 ----------------
    {
        "id": "r-t1-cafe",
        "level": "topik1",
        "badge": "TOPIK 1",
        "category": "Daily Life",
        "title_ko": "조용한 카페에서 공부해요",
        "title_en": "Studying at a Quiet Café",
        "source_tag": "Sejong 1–2 · Vitamin 1",
        "sentences": [
            {
                "full_ko": "주말에는 보통 집 근처에 있는 조용한 카페에 가요.",
                "chunks": [
                    _c("주말에는", "ju-ma-re-neun", "on weekends", "週末には", "c1"),
                    _c("보통", "bo-tong", "usually (90%)", "普通・たいてい", "c2"),
                    _c("집 근처에 있는", "jip geun-cheo-e in-neun", "near my home", "家の近所にある", "c3"),
                    _c("조용한 카페에 가요.", "jo-yong-han ka-pe-e ga-yo.", "go to a quiet café", "静かなカフェへ行く", "c4"),
                ],
            },
            {
                "full_ko": "따뜻한 라떼를 한 잔 시키고 창가 자리에 앉아요.",
                "chunks": [
                    _c("따뜻한 라떼를", "tta-tteu-tan la-tte-reul", "a warm latte", "温かいラテを", "c1"),
                    _c("한 잔 시키고", "han jan si-ki-go", "order one cup and", "一杯注文して", "c2"),
                    _c("창가 자리에", "chang-kka ja-ri-e", "at a window seat", "窓際の席に", "c3"),
                    _c("앉아요.", "an-ja-yo.", "sit down", "座る", "c4"),
                ],
            },
            {
                "full_ko": "집보다 카페에서 공부하면 집중이 더 잘 돼요.",
                "chunks": [
                    _c("집보다", "jip-ppo-da", "than at home", "家より", "c1"),
                    _c("카페에서 공부하면", "ka-pe-e-seo gong-bu-ha-myeon", "if I study at a café", "カフェで勉強すると", "c2"),
                    _c("집중이", "jip-jjung-i", "concentration", "集中が", "c3"),
                    _c("더 잘 돼요.", "deo jal dwae-yo.", "works even better", "もっとうまくいく", "c4"),
                ],
            },
        ],
        "full_translation_en": "On weekends, I usually go to a quiet café near my house. I order a warm latte and sit by the window. When I study at a café rather than home, I concentrate much better.",
        "full_translation_zh": "周末我通常会去家附近的安静咖啡馆，点一杯热拿铁坐在窗边。比起在家里，在咖啡馆学习更能集中注意力。",
        "key_notes": [
            "Particle contrast: 카페에 가요 (destination = に) vs 카페에서 공부하면 (action location = で).",
            "Comparison: 집보다 … 더 잘 돼요 (more than home).",
        ],
    },
    {
        "id": "r-t1-convstore",
        "level": "topik1",
        "badge": "TOPIK 1",
        "category": "Food & City",
        "title_ko": "한국 편의점의 밤",
        "title_en": "Korean Convenience Stores at Night",
        "source_tag": "Sejong 1–2 · Everyday Korea",
        "sentences": [
            {
                "full_ko": "한국에는 골목마다 편의점이 있어서 정말 편리해요.",
                "chunks": [
                    _c("한국에는", "han-gu-ge-neun", "in Korea", "韓国には", "c1"),
                    _c("골목마다", "gol-mong-ma-da", "on every alley", "路地ごとに", "c2"),
                    _c("편의점이 있어서", "pyeo-nui-jeo-mi i-sseo-seo", "there's a convenience store so", "コンビニがあって", "c3"),
                    _c("정말 편리해요.", "jeong-mal pyeol-li-hae-yo.", "it's really convenient", "本当に便利です", "c4"),
                ],
            },
            {
                "full_ko": "밤에 배가 고플 때 삼각김밥하고 컵라면을 자주 사 먹어요.",
                "chunks": [
                    _c("밤에 배가 고플 때", "ba-me bae-ga go-peul ttae", "when hungry at night", "夜にお腹が空いた時", "c1"),
                    _c("삼각김밥하고", "sam-gak-kkim-ppa-pa-go", "triangle kimbap and", "おにぎりと", "c2"),
                    _c("컵라면을", "keom-na-myeo-neul", "cup ramen", "カップラーメンを", "c3"),
                    _c("자주 사 먹어요.", "ja-ju sa meo-geo-yo.", "often buy and eat", "よく買って食べます", "c4"),
                ],
            },
            {
                "full_ko": "요즘은 도시락 종류도 많아서 한 끼 식사로 충분해요.",
                "chunks": [
                    _c("요즘은", "yo-jeu-meun", "these days", "最近は", "c1"),
                    _c("도시락 종류도 많아서", "do-si-rak jong-nyu-do ma-na-seo", "there are many bento types too so", "弁当の種類も多くて", "c2"),
                    _c("한 끼 식사로", "han kki sik-ssa-ro", "as a full meal", "一食の食事として", "c3"),
                    _c("충분해요.", "chung-bu-nae-yo.", "it's enough", "十分です", "c4"),
                ],
            },
        ],
        "full_translation_en": "In Korea, there is a convenience store on every alley, so it's really convenient. When I'm hungry at night, I often buy triangle kimbap and cup ramen. These days there are many kinds of bentos too, so it's plenty for a full meal.",
        "full_translation_zh": "韩国每条巷子都有便利店，非常方便。晚上肚子饿的时候，我经常买三角紫菜包饭和杯面吃。最近便当的种类也很多，当一顿正餐完全足够。",
        "key_notes": [
            "Look at the particles: 골목마다 (every alley = 〜ごとに), 식사로 (as a meal = 〜として).",
            "Sound changes: 컵라면 → [컴나면] (nasalization), 편리해요 → [펼리해요] (liquidization).",
        ],
    },
    {
        "id": "r-t1-hangang",
        "level": "topik1",
        "badge": "TOPIK 1",
        "category": "Leisure",
        "title_ko": "주말에 한강 공원에 가요",
        "title_en": "Going to Hangang Park on the Weekend",
        "source_tag": "Vitamin 1 · Seoul Life",
        "sentences": [
            {
                "full_ko": "날씨가 좋은 토요일에는 친구들과 한강 공원에 가요.",
                "chunks": [
                    _c("날씨가 좋은 토요일에는", "nal-ssi-ga jo-eun to-yo-i-re-neun", "on sunny Saturdays", "天気が良い土曜日には", "c1"),
                    _c("친구들과", "chin-gu-deul-gwa", "with friends", "友達と", "c2"),
                    _c("한강 공원에 가요.", "han-gang gong-wo-ne ga-yo.", "go to Hangang Park", "漢江公園へ行きます", "c3"),
                ],
            },
            {
                "full_ko": "자전거를 타고 강 바람을 맞으면 기분이 아주 상쾌해요.",
                "chunks": [
                    _c("자전거를 타고", "ja-jeon-geo-reul ta-go", "ride a bicycle and", "自転車に乗って", "c1"),
                    _c("강 바람을 맞으면", "gang ba-ra-meul ma-jeu-myeon", "if you feel the river breeze", "川の風に当たると", "c2"),
                    _c("기분이 아주 상쾌해요.", "gi-bu-ni a-ju sang-kwae-hae-yo.", "it feels super refreshing", "気分がとても爽快です", "c3"),
                ],
            },
            {
                "full_ko": "해가 질 때 돗자리에 앉아서 치킨을 먹으면 하루가 완벽해요.",
                "chunks": [
                    _c("해가 질 때", "hae-ga jil ttae", "when the sun sets", "日が沈む時", "c1"),
                    _c("돗자리에 앉아서", "dot-jja-ri-e an-ja-seo", "sit on a picnic mat and", "レジャーシートに座って", "c2"),
                    _c("치킨을 먹으면", "chi-ki-neul meo-geu-myeon", "if we eat fried chicken", "チキンを食べれば", "c3"),
                    _c("하루가 완벽해요.", "ha-ru-ga wan-byeo-kae-yo.", "the day is perfect", "一日が完璧です", "c4"),
                ],
            },
        ],
        "full_translation_en": "On sunny Saturdays, I go to Hangang Park with friends. Riding a bike and feeling the river breeze feels super refreshing. Sitting on a picnic mat eating fried chicken at sunset makes the day perfect.",
        "full_translation_zh": "天气好的星期六我会和朋友去汉江公园。骑着自行车吹着江风，心情非常爽快。日落时坐在野餐垫上吃炸鸡，这一天就完美了。",
        "key_notes": [
            "Classic Korean verb collocation: 바람을 맞다 (to catch/feel the wind), 해가 지다 (the sun sets).",
            "Sino-Korean cognates: 토요일(土曜日), 공원(公園), 자전거(自転車), 상쾌(爽快), 완벽(完璧).",
        ],
    },
    # ---------------- TOPIK 2 ----------------
    {
        "id": "r-t2-subway",
        "level": "topik2",
        "badge": "TOPIK 2",
        "category": "Travel & City",
        "title_ko": "서울 지하철은 정말 편리해요",
        "title_en": "The Seoul Subway Is Really Convenient",
        "source_tag": "Sejong 3 · Vitamin 2",
        "sentences": [
            {
                "full_ko": "서울에 여행 갔을 때 지하철을 자주 탔어요.",
                "chunks": [
                    _c("서울에 여행 갔을 때", "seo-u-re yeo-haeng ga-sseul ttae", "when I traveled to Seoul", "ソウルへ旅行に行った時", "c1"),
                    _c("지하철을", "ji-ha-cheo-reul", "the subway", "地下鉄を", "c2"),
                    _c("자주 탔어요.", "ja-ju ta-sseo-yo.", "rode often (70%)", "よく乗った", "c3"),
                ],
            },
            {
                "full_ko": "처음에는 노선이 복잡해 보여서 길을 잃을 것 같았어요.",
                "chunks": [
                    _c("처음에는", "cheo-eu-me-neun", "at first", "最初は", "c1"),
                    _c("노선이 복잡해 보여서", "no-seo-ni bok-jja-pae bo-yeo-seo", "lines looked complex so", "路線が複雑に見えて", "c2"),
                    _c("길을 잃을 것 같았어요.", "gi-reul i-reul kkeot ga-ta-sseo-yo.", "felt like I'd get lost", "道に迷いそうだった", "c3"),
                ],
            },
            {
                "full_ko": "하지만 역마다 색깔과 번호가 잘 표시되어 있어서 금방 익숙해지게 됐어요.",
                "chunks": [
                    _c("하지만", "ha-ji-man", "however", "しかし", "c4"),
                    _c("역마다 색깔과 번호가", "yeong-ma-da saek-kkal-gwa beo-no-ga", "colors & numbers at each station", "駅ごとに色と番号が", "c1"),
                    _c("잘 표시되어 있어서", "jal pyo-si-doe-eo i-sseo-seo", "were clearly displayed so", "よく表示されていて", "c2"),
                    _c("금방 익숙해지게 됐어요.", "geum-bang ik-ssu-kae-ji-ge dwae-sseo-yo.", "I quickly got used to it", "すぐ慣れるようになった", "c3"),
                ],
            },
            {
                "full_ko": "교통카드 하나로 버스도 환승할 수 있으니까 꼭 이용해 보세요!",
                "chunks": [
                    _c("교통카드 하나로", "gyo-tong-ka-deu ha-na-ro", "with one transit card", "交通カード1枚で", "c1"),
                    _c("버스도 환승할 수 있으니까", "beo-sseu-do hwan-seung-hal su i-sseu-ni-kka", "since you can transfer to buses too", "バスにも乗り換えできるから", "c2"),
                    _c("꼭 이용해 보세요!", "kkok i-yong-hae bo-se-yo!", "definitely try using it!", "ぜひ利用してみてください！", "c3"),
                ],
            },
        ],
        "full_translation_en": "When I traveled to Seoul, I rode the subway often. At first, the lines looked complicated so I thought I'd get lost. However, colors and numbers are clearly marked at every station, so I quickly got used to it. Since you can even transfer to buses with a single transit card, definitely give it a try!",
        "full_translation_zh": "去首尔旅行的时候我经常坐地铁。一开始路线看起来很复杂，感觉会迷路。不过每个车站的颜色和编号都标示得很清楚，所以我很快就习惯了。用一张交通卡还能换乘公交车，一定要试试看！",
        "key_notes": [
            "Sejong 3 grammar in action: -아/어 보이다 (looked complex), -(으)ㄹ 것 같다, -게 됐어요 (came to get used to), -(으)니까 + -아/어 보세요.",
            "Sino-Korean speed-reading: 지하철(地下鉄), 노선(路線), 복잡(複雑), 표시(表示), 환승(換乗).",
        ],
    },
    {
        "id": "r-t2-solo-travel",
        "level": "topik2",
        "badge": "TOPIK 2",
        "category": "Travel & Lifestyle",
        "title_ko": "혼자 여행하는 이유",
        "title_en": "Why I Travel Solo",
        "source_tag": "Sejong 3 Midpoint · Reading Drill",
        "sentences": [
            {
                "full_ko": "예전에는 친구와 같이 여행하곤 했는데, 요즘은 혼자 떠나는 여행이 더 좋아요.",
                "chunks": [
                    _c("예전에는", "ye-jeo-ne-neun", "in the past", "以前は", "c1"),
                    _c("친구와 같이 여행하곤 했는데,", "chin-gu-wa ga-chi yeo-haeng-ha-gon haen-neun-de,", "used to travel with friends, but", "友達とよく旅行したものだが", "c2"),
                    _c("요즘은 혼자 떠나는 여행이", "yo-jeu-meun hon-ja tteo-na-neun yeo-haeng-i", "these days, traveling solo", "最近は一人で発つ旅が", "c3"),
                    _c("더 좋아요.", "deo jo-a-yo.", "is even better", "もっと好きです", "c4"),
                ],
            },
            {
                "full_ko": "혼자 가면 일정을 내 마음대로 바꿀 수 있거든요.",
                "chunks": [
                    _c("혼자 가면", "hon-ja ga-myeon", "if I go alone", "一人で行けば", "c1"),
                    _c("일정을", "il-jjeong-eul", "the schedule", "日程を", "c2"),
                    _c("내 마음대로", "nae ma-eum-dae-ro", "however I like", "思い通りに", "c3"),
                    _c("바꿀 수 있거든요.", "ba-kkul su it-kkeo-deu-nyo.", "because I can change (you see)", "変えられるんですよ", "c4"),
                ],
            },
            {
                "full_ko": "길을 걷다가 예쁜 서점을 발견하면 들어가서 한 시간 동안 구경하기도 해요.",
                "chunks": [
                    _c("길을 걷다가", "gi-reul geot-tta-ga", "while walking down the street", "道を歩いていて", "c1"),
                    _c("예쁜 서점을 발견하면", "ye-ppeun seo-jeo-meul bal-gyeo-na-myeon", "if I spot a pretty bookstore", "素敵な書店を発見したら", "c2"),
                    _c("들어가서", "deu-reo-ga-seo", "go inside and", "入って", "c3"),
                    _c("한 시간 동안 구경하기도 해요.", "han si-gan dong-an gu-gyeong-ha-gi-do hae-yo.", "sometimes browse for an hour", "1時間見物したりもする", "c4"),
                ],
            },
        ],
        "full_translation_en": "In the past I used to travel with friends, but these days I prefer traveling solo. You see, when I go alone, I can change my schedule however I like. If I spot a pretty bookstore while walking down the street, I sometimes go inside and browse for an hour.",
        "full_translation_zh": "以前我常和朋友一起旅行，但最近更喜欢独自出发的旅行。因为一个人去的话可以随心所欲地更改日程嘛。在路上走着走着发现一家漂亮的书店，有时也会进去逛上一个小时。",
        "key_notes": [
            "3 Sejong 3 stars in 3 sentences: -곤 했다 (used to), -거든요 (you see, it's because...), -기도 해요 (sometimes also do).",
        ],
    },
    {
        "id": "r-t2-seasons",
        "level": "topik2",
        "badge": "TOPIK 2",
        "category": "Culture",
        "title_ko": "한국의 사계절과 옷차림",
        "title_en": "Korea's Four Seasons & What to Wear",
        "source_tag": "Vitamin 2 · Everyday Culture",
        "sentences": [
            {
                "full_ko": "한국은 사계절이 뚜렷해서 계절마다 분위기가 완전히 달라요.",
                "chunks": [
                    _c("한국은 사계절이 뚜렷해서", "han-gu-geun sa-gye-jeo-ri ttu-ryeo-tae-seo", "Korea's 4 seasons are distinct so", "韓国は四季がはっきりしていて", "c1"),
                    _c("계절마다", "gye-jeol-ma-da", "each season", "季節ごとに", "c2"),
                    _c("분위기가 완전히 달라요.", "bu-nwi-gi-ga wan-jeo-ni dal-la-yo.", "the vibe is totally different", "雰囲気が完全に違います", "c3"),
                ],
            },
            {
                "full_ko": "봄에는 벚꽃이 피고 가을에는 단풍이 예뻐서 여행하기에 가장 좋아요.",
                "chunks": [
                    _c("봄에는 벚꽃이 피고", "bo-me-neun beot-kko-chi pi-go", "in spring cherry blossoms bloom and", "春には桜が咲き", "c1"),
                    _c("가을에는 단풍이 예뻐서", "ga-eu-re-neun dan-pung-i ye-ppeo-seo", "in autumn foliage is pretty so", "秋には紅葉が綺麗で", "c2"),
                    _c("여행하기에 가장 좋아요.", "yeo-haeng-ha-gi-e ga-jang jo-a-yo.", "it's best for traveling", "旅行するのに一番良いです", "c3"),
                ],
            },
            {
                "full_ko": "반면에 겨울에는 영하로 내려가는 날이 많아서 두꺼운 패딩을 꼭 챙겨야 해요.",
                "chunks": [
                    _c("반면에", "ban-myeo-ne", "on the other hand", "反面・一方で", "c4"),
                    _c("겨울에는 영하로 내려가는 날이 많아서", "gyeo-u-re-neun yeong-ha-ro nae-ryeo-ga-neun na-ri ma-na-seo", "in winter many days drop below zero so", "冬は氷点下に下がる日が多くて", "c1"),
                    _c("두꺼운 패딩을 꼭 챙겨야 해요.", "du-kkeo-un pae-ding-eul kkok chaeng-gyeo-ya hae-yo.", "you must pack a thick puffer jacket", "厚手のダウンを必ず用意しないと", "c2"),
                ],
            },
        ],
        "full_translation_en": "Korea has four distinct seasons, so the atmosphere changes completely each season. Spring has cherry blossoms and autumn has gorgeous foliage, making them the best times to travel. On the other hand, many winter days drop below freezing, so you must pack a thick puffer jacket.",
        "full_translation_zh": "韩国四季分明，每个季节的氛围完全不同。春天樱花盛开，秋天红叶很美，最适合旅行。相反，冬天有很多零下的日子，一定要准备好厚羽绒服。",
        "key_notes": [
            "Useful vocab: 사계절(四季節), 단풍(紅葉), 영하(零下), 챙기다 (to pack/bring along).",
        ],
    },
    {
        "id": "r-t2-marriage",
        "level": "topik2",
        "badge": "TOPIK 2",
        "category": "Personal Essay",
        "title_ko": "결혼하지 않아요",
        "title_en": "Not Getting Married (Reference Essay)",
        "source_tag": "Personal Essay · Sejong 2–3",
        "sentences": [
            {
                "full_ko": "미래에 결혼하지 않아요. 인생은 부부가 함께하는 것이 아니에요.",
                "chunks": [
                    _c("미래에", "mi-rae-e", "in the future", "未来(みらい)", "c1"),
                    _c("결혼하지 않아요.", "gyeol-ho-na-ji a-na-yo.", "won't marry", "結婚しない", "c2"),
                    _c("인생은", "in-saeng-eun", "life (topic)", "人生は", "c3"),
                    _c("부부가", "bu-bu-ga", "a couple", "夫婦が", "c4"),
                    _c("함께하는 것이", "ham-kke-ha-neun geo-si", "being together", "一緒にすること", "c1"),
                    _c("아니에요.", "a-ni-e-yo.", "is not", "ではない", "c2"),
                ],
            },
            {
                "full_ko": "나에게 자유를 더 선호해. 스스로를 존중하고, 여행하며, 일하고, 공부를 하고 싶어.",
                "chunks": [
                    _c("나에게", "na-e-ge", "for me", "私には", "c1"),
                    _c("자유를 더 선호해.", "ja-yu-reul deo seon-ho-hae.", "prefer freedom more", "自由を選好(好む)", "c2"),
                    _c("스스로를", "seu-seu-ro-reul", "myself", "自分自身を", "c3"),
                    _c("존중하고,", "jon-jung-ha-go,", "respect, and", "尊重して", "c4"),
                    _c("여행하며,", "yeo-haeng-ha-myeo,", "travel, and", "旅行しながら", "c1"),
                    _c("일하고,", "i-ra-go,", "work, and", "働いて", "c2"),
                    _c("공부를 하고 싶어.", "gong-bu-reul ha-go si-peo.", "want to study", "勉強したい", "c3"),
                ],
            },
            {
                "full_ko": "나는 혼자서 단순함과 행복을 느끼는 것을 좋아해. 모든 사람은 자신의 선택을 하기를 원해.",
                "chunks": [
                    _c("나는 혼자서", "na-neun hon-ja-seo", "I alone", "私は一人で", "c1"),
                    _c("단순함과 행복을", "dan-su-nam-gwa haeng-bo-geul", "simplicity & happiness", "単純さと幸福を", "c2"),
                    _c("느끼는 것을 좋아해.", "neu-kki-neun geo-seul jo-a-hae.", "like feeling", "感じるのが好き", "c3"),
                    _c("모든 사람은", "mo-deun sa-ra-meun", "everyone", "すべての人は", "c4"),
                    _c("자신의 선택을 하기를 원해.", "ja-si-ne seon-tae-geul ha-gi-reul wo-nae.", "wants to make their own choice", "自身の選択を望む", "c1"),
                ],
            },
        ],
        "full_translation_en": "I don't plan to get married in the future. Life isn't just about a couple being together. I prefer freedom; I want to respect myself, travel, work, and study. I love feeling simplicity and happiness on my own. Everyone wants to make their own choices.",
        "full_translation_zh": "我未来不想结婚。人生不只是夫妻两个人在一起的事情。我更喜欢自由，想尊重自己、旅行、工作和学习。我喜欢独自感受简单和幸福。每个人都希望做出自己的选择。",
        "key_notes": [
            "Hanja/JP cognates: 미래(未来), 결혼(結婚), 인생(人生), 자유(自由), 존중(尊重), 단순(単純), 행복(幸福), 선택(選択).",
        ],
    },
    # ---------------- TOPIK 3 ----------------
    {
        "id": "r-t3-sleep",
        "level": "topik3",
        "badge": "TOPIK 3",
        "category": "Health & Essay",
        "title_ko": "잠이 부족한 현대인",
        "title_en": "Sleep-Deprived Modern People",
        "source_tag": "TOPIK II Reading Style · Vitamin 3",
        "sentences": [
            {
                "full_ko": "요즘 스마트폰을 보느라고 늦게 자는 사람이 점점 늘고 있습니다.",
                "chunks": [
                    _c("요즘", "yo-jeum", "these days", "最近", "c1"),
                    _c("스마트폰을 보느라고", "seu-ma-teu-po-neul bo-neu-ra-go", "because of watching smartphones", "スマホを見るのに夢中で", "c2"),
                    _c("늦게 자는 사람이", "neut-kke ja-neun sa-ra-mi", "people who sleep late", "遅く寝る人が", "c3"),
                    _c("점점 늘고 있습니다.", "jeom-jeom neul-go i-sseum-ni-da.", "are gradually increasing", "ますます増えている", "c4"),
                ],
            },
            {
                "full_ko": "잠이 부족하면 낮에 집중력이 떨어질 뿐만 아니라 건강에도 안 좋은 영향을 미칩니다.",
                "chunks": [
                    _c("잠이 부족하면", "ja-mi bu-jo-ka-myeon", "if sleep is lacking", "睡眠が不足すると", "c1"),
                    _c("낮에 집중력이", "na-je jip-jjung-nyeo-gi", "daytime focus", "昼間の集中力が", "c2"),
                    _c("떨어질 뿐만 아니라", "tteo-reo-jil ppun-man a-ni-ra", "not only drops, but also", "落ちるだけでなく", "c3"),
                    _c("건강에도 안 좋은 영향을 미칩니다.", "geon-gang-e-do an jo-eun yeong-hyang-eul mi-chim-ni-da.", "negatively affects health too", "健康にも悪い影響を与える", "c4"),
                ],
            },
            {
                "full_ko": "따라서 자기 한 시간 전에는 화면을 끄고 책을 읽는 습관을 들이는 것이 좋습니다.",
                "chunks": [
                    _c("따라서", "tta-ra-seo", "therefore (formal)", "したがって", "c1"),
                    _c("자기 한 시간 전에는", "ja-gi han si-gan jeo-ne-neun", "one hour before bed", "寝る1時間前には", "c2"),
                    _c("화면을 끄고", "hwa-myeo-neul kkeu-go", "turn off screens and", "画面を消して", "c3"),
                    _c("습관을 들이는 것이 좋습니다.", "seup-kkwa-neul deu-ri-neun geo-si jo-sseum-ni-da.", "it's good to build the habit", "習慣をつけるのがよい", "c4"),
                ],
            },
        ],
        "full_translation_en": "These days, more and more people sleep late because they are busy looking at smartphones. When sleep is lacking, not only does daytime concentration drop, it also negatively impacts health. Therefore, it's good to build a habit of turning off screens an hour before bed and reading.",
        "full_translation_zh": "最近因为看智能手机而晚睡的人越来越多。睡眠不足不仅会导致白天注意力下降，还会对健康产生不良影响。因此，最好养成睡前一小时关闭屏幕、看书的习惯。",
        "key_notes": [
            "TOPIK II collocations: 영향을 미치다 (影響を与える), 습관을 들이다 (習慣をつける).",
        ],
    },
    {
        "id": "r-t3-habits",
        "level": "topik3",
        "badge": "TOPIK 3",
        "category": "Self-Growth",
        "title_ko": "작은 습관이 만드는 변화",
        "title_en": "Changes Made by Small Habits",
        "source_tag": "TOPIK II Essay · Motivation",
        "sentences": [
            {
                "full_ko": "외국어를 배울 때 처음부터 너무 완벽하게 하려고 하면 쉽게 지치기 마련입니다.",
                "chunks": [
                    _c("외국어를 배울 때", "oe-gu-geo-reul bae-ul ttae", "when learning a foreign language", "外国語を学ぶ時", "c1"),
                    _c("처음부터 너무 완벽하게", "cheo-eum-bu-teo neo-mu wan-byeo-ka-ge", "too perfectly from the start", "最初から完璧に", "c2"),
                    _c("하려고 하면", "ha-ryeo-go ha-myeon", "if you try to do", "しようとすると", "c3"),
                    _c("쉽게 지치기 마련입니다.", "swip-kke ji-chi-gi ma-ryeo-nim-ni-da.", "you're bound to burn out easily", "すぐ疲れがちです", "c4"),
                ],
            },
            {
                "full_ko": "그 대신 하루에 한두 쪽씩 꾸준히 읽다 보면 어느새 실력이 크게 늘어 있을 것입니다.",
                "chunks": [
                    _c("그 대신", "geu dae-sin", "instead", "その代わり", "c1"),
                    _c("하루에 한두 쪽씩", "ha-ru-e han-du jjok-ssik", "1–2 pages a day", "1日1〜2ページずつ", "c2"),
                    _c("꾸준히 읽다 보면", "kku-ju-ni ik-tta bo-myeon", "if you keep reading steadily", "コツコツ読み続けるうちに", "c3"),
                    _c("어느새 실력이 크게 늘어 있을 것입니다.", "eo-neu-sae sil-lyeo-gi keu-ge neu-reo i-sseul kkeo-sim-ni-da.", "before you know it your skill will have grown", "いつの間にか実力が大きく伸びているでしょう", "c4"),
                ],
            },
        ],
        "full_translation_en": "When learning a foreign language, if you try to be too perfect from the start, you're bound to burn out easily. Instead, if you steadily read one or two pages a day, before you know it your skills will have grown tremendously.",
        "full_translation_zh": "学习外语时，如果一开始就想做到太完美，往往很容易感到疲惫。相反，如果每天坚持读一两页，不知不觉中你的实力就会大幅提升。",
        "key_notes": [
            "Grammar spotted: -기 마련이다 (bound to = 〜がちだ), -다 보면 (if you keep doing…).",
        ],
    },
    {
        "id": "r-t3-kagong",
        "level": "topik3",
        "badge": "TOPIK 3",
        "category": "Society",
        "title_ko": "한국의 카페 문화와 카공족",
        "title_en": "Korean Café Culture & Café-Studiers",
        "source_tag": "Modern Korea · TOPIK 3 Reading",
        "sentences": [
            {
                "full_ko": "한국에서는 카페에서 노트북을 켜고 공부하거나 일하는 '카공족'을 쉽게 볼 수 있습니다.",
                "chunks": [
                    _c("한국에서는", "han-gu-ge-seo-neun", "in Korea", "韓国では", "c1"),
                    _c("카페에서 노트북을 켜고", "ka-pe-e-seo no-teu-bu-geul kyeo-go", "open a laptop at a café and", "カフェでノートPCを開いて", "c2"),
                    _c("공부하거나 일하는 '카공족'을", "gong-bu-ha-geo-na i-ra-neun ka-gong-jo-geul", "café-studiers who study or work", "勉強や仕事をする人を", "c3"),
                    _c("쉽게 볼 수 있습니다.", "swip-kke bol su i-sseum-ni-da.", "can easily be seen", "よく見かけます", "c4"),
                ],
            },
            {
                "full_ko": "적당한 소음이 오히려 집중에 도움이 되기 때문에 도서관보다 카페를 선호하는 편입니다.",
                "chunks": [
                    _c("적당한 소음이", "jeok-ttang-han so-eu-mi", "moderate background noise", "適度な雑音が", "c1"),
                    _c("오히려 집중에 도움이 되기 때문에", "o-hi-ryeo jip-jjung-e do-u-mi doe-gi ttae-mu-ne", "rather helps focus so", "むしろ集中に役立つため", "c2"),
                    _c("도서관보다 카페를", "do-seo-gwan-bo-da ka-pe-reul", "cafés over libraries", "図書館よりカフェを", "c3"),
                    _c("선호하는 편입니다.", "seon-ho-ha-neun pyeo-nim-ni-da.", "they tend to prefer", "好む方です", "c4"),
                ],
            },
        ],
        "full_translation_en": "In Korea, you can easily see 'kagongjok' — people who open laptops to study or work at cafés. Because moderate background noise actually helps concentration, they tend to prefer cafés over libraries.",
        "full_translation_zh": "在韩国很容易看到在咖啡馆打开笔记本学习或工作的“咖啡馆学习族”。因为适度的白噪音反而有助于集中注意力，所以他们往往更喜欢咖啡馆而不是图书馆。",
        "key_notes": [
            "Notice 오히려 (rather / on the contrary = むしろ) and -는 편이다 (tend to = 〜な方だ).",
        ],
    },
    # ---------------- TOPIK 4 ----------------
    {
        "id": "r-t4-single",
        "level": "topik4",
        "badge": "TOPIK 4",
        "category": "Society & Economy",
        "title_ko": "1인 가구 증가와 소비 변화",
        "title_en": "Rise of Single-Person Households & Consumption",
        "source_tag": "Classic TOPIK II Essay Topic",
        "sentences": [
            {
                "full_ko": "최근 한국 사회에서는 1인 가구가 빠르게 증가함에 따라 소비 패턴도 크게 달라지고 있다.",
                "chunks": [
                    _c("최근 한국 사회에서는", "choe-geun han-guk sa-hoe-e-seo-neun", "in recent Korean society", "最近の韓国社会では", "c1"),
                    _c("1인 가구가 빠르게 증가함에 따라", "i-rin ga-gu-ga ppa-reu-ge jeung-ga-ha-me tta-ra", "as single households rapidly increase", "単身世帯の急増に伴い", "c2"),
                    _c("소비 패턴도", "so-bi pae-teon-do", "consumption patterns too", "消費パターンも", "c3"),
                    _c("크게 달라지고 있다.", "keu-ge dal-la-ji-go it-tta.", "are changing greatly", "大きく変わっている", "c4"),
                ],
            },
            {
                "full_ko": "대용량 제품보다 소포장 식재료나 소형 가전제품의 수요가 꾸준히 늘고 있는 셈이다.",
                "chunks": [
                    _c("대용량 제품보다", "dae-yong-nyang je-pum-bo-da", "rather than bulk products", "大容量製品より", "c1"),
                    _c("소포장 식재료나 소형 가전제품의", "so-po-jang sik-jjae-ryo-na so-hyeong ga-jeon-je-pu-me", "small-pack groceries & compact appliances'", "小包装食材や小型家電の", "c2"),
                    _c("수요가 꾸준히 늘고 있는 셈이다.", "su-yo-ga kku-ju-ni neul-go in-neun se-mi-da.", "demand is essentially growing steadily", "需要が着実に増えているわけだ", "c3"),
                ],
            },
        ],
        "full_translation_en": "In recent Korean society, as single-person households rapidly increase, consumption patterns are also shifting dramatically. Rather than bulk items, demand for small-pack groceries and compact appliances is steadily rising.",
        "full_translation_zh": "在最近的韩国社会，随着单人家庭的快速增加，消费模式也发生了很大变化。比起大容量商品，小包装食材和小型家电的需求正在持续增长。",
        "key_notes": [
            "Exact TOPIK Q53/Q54 vocabulary: 증가함에 따라 (〜に伴い), 수요가 늘다 (需要が増える), -는 셈이다.",
        ],
    },
    {
        "id": "r-t4-detox",
        "level": "topik4",
        "badge": "TOPIK 4",
        "category": "Tech & Mind",
        "title_ko": "디지털 디톡스가 필요한 이유",
        "title_en": "Why We Need a Digital Detox",
        "source_tag": "TOPIK 4 Reading Practice",
        "sentences": [
            {
                "full_ko": "아침에 눈을 뜨자마자 스마트폰 알림부터 확인하는 것이 현대인의 일상이 되었다.",
                "chunks": [
                    _c("아침에 눈을 뜨자마자", "a-chi-me nu-neul tteu-ja-ma-ja", "as soon as opening eyes in the morning", "朝目を開けるやいなや", "c1"),
                    _c("스마트폰 알림부터 확인하는 것이", "seu-ma-teu-pon al-lim-bu-teo hwa-gi-na-neun geo-si", "checking phone notifications first", "スマホの通知から確認することが", "c2"),
                    _c("현대인의 일상이 되었다.", "hyeon-dae-i-ne il-ssang-i doe-eot-tta.", "has become daily life for modern people", "現代人の日常になった", "c3"),
                ],
            },
            {
                "full_ko": "정보를 놓칠까 봐 화면을 계속 들여다보다간 오히려 뇌가 쉽게 피로해지기 일쑤이다.",
                "chunks": [
                    _c("정보를 놓칠까 봐", "jeong-bo-reul no-chil-kka bwa", "worried about missing info", "情報を逃すかと思って", "c1"),
                    _c("화면을 계속 들여다보다간", "hwa-myeo-neul gye-sok deu-ryeo-da-bo-da-gan", "if you keep staring at screens", "画面を見続けていると", "c2"),
                    _c("오히려 뇌가 쉽게 피로해지기 일쑤이다.", "o-hi-ryeo noe-ga swip-kke pi-ro-hae-ji-gi il-ssu-i-da.", "your brain all too often fatigues easily", "むしろ脳が疲れがちになる", "c3"),
                ],
            },
        ],
        "full_translation_en": "Checking smartphone notifications the moment we open our eyes has become everyday life for modern people. If you keep staring at screens afraid of missing information, your brain all too often becomes fatigued.",
        "full_translation_zh": "早上刚一睁眼就先看手机通知，已经成为现代人的日常。生怕错过信息而一直盯着屏幕的话，大脑反而常常很容易疲劳。",
        "key_notes": [
            "4 TOPIK 4 patterns packed cleanly: -자마자, -(으)ㄹ까 봐, -다간, -기 일쑤이다!",
        ],
    },
    # ---------------- TOPIK 5–6 ----------------
    {
        "id": "r-t56-ai",
        "level": "topik56",
        "badge": "TOPIK 5–6",
        "category": "Editorial & Tech",
        "title_ko": "인공지능 시대의 인간 고유성",
        "title_en": "Human Uniqueness in the Age of AI",
        "source_tag": "TOPIK 5–6 Editorial Style",
        "sentences": [
            {
                "full_ko": "인공지능 기술이 눈부시게 발전함에 따라 단순 반복 업무는 물론 창작 영역까지 빠르게 변화하고 있다.",
                "chunks": [
                    _c("인공지능 기술이 눈부시게 발전함에 따라", "in-gong-ji-neung gi-su-ri nun-bu-si-ge bal-jjeo-na-me tta-ra", "as AI tech advances dazzlingly", "AI技術の目覚ましい発展に伴い", "c1"),
                    _c("단순 반복 업무는 물론", "dan-sun ban-bok eom-mu-neun mul-lon", "not only simple repetitive tasks", "単純反復業務はもちろん", "c2"),
                    _c("창작 영역까지 빠르게 변화하고 있다.", "chang-jak yeong-yeok-kka-ji ppa-reu-ge byeon-hwa-ha-go it-tta.", "even creative fields are changing rapidly", "創作領域まで急速に変化している", "c3"),
                ],
            },
            {
                "full_ko": "그러나 기계가 효율성을 높여 줄 뿐더러 방대한 자료를 처리할 수 있다 해도 인간의 공감 능력마저 대체하기는 어렵다.",
                "chunks": [
                    _c("그러나 기계가 효율성을 높여 줄 뿐더러", "geu-reo-na gi-gye-ga hyo-yul-sseong-eul no-pyeo jul ppun-deo-reo", "however, not only do machines raise efficiency", "しかし機械が効率を高めるばかりでなく", "c1"),
                    _c("방대한 자료를 처리할 수 있다 해도", "bang-dae-han ja-ryo-reul cheo-ri-hal su it-tta hae-do", "even if they can process vast data", "膨大な資料を処理できるとしても", "c2"),
                    _c("인간의 공감 능력마저", "in-ga-ne gong-gam neung-nyeong-ma-jeo", "even human empathy itself", "人間の共感能力まで", "c3"),
                    _c("대체하기는 어렵다.", "dae-che-ha-gi-neun eo-ryeop-tta.", "is hard to replace", "代替するのは難しい", "c4"),
                ],
            },
        ],
        "full_translation_en": "As AI technology advances rapidly, not only simple repetitive work but even creative domains are transforming quickly. However, even though machines raise efficiency and process vast data, it remains difficult to replace human empathy itself.",
        "full_translation_zh": "随着人工智能技术的飞速发展，不仅是简单重复的工作，连创作领域也在迅速变化。然而，即便机器不仅能提高效率还能处理海量资料，也难以替代人类的共情能力。",
        "key_notes": [
            "TOPIK 5–6 rhetoric: -(으)ㅁ에 따라, -는 물론, -(으)ㄹ 뿐더러, N-마저, 대체하다(代替).",
        ],
    },
    {
        "id": "r-t56-climate",
        "level": "topik56",
        "badge": "TOPIK 5–6",
        "category": "Environment & Policy",
        "title_ko": "기후 변화와 지속 가능한 도시",
        "title_en": "Climate Change & Sustainable Cities",
        "source_tag": "TOPIK 6 Reading Passage Style",
        "sentences": [
            {
                "full_ko": "기후 변화로 인해 극단적인 폭염과 폭우가 잦아지면서 전 세계 도시들이 새로운 대안을 모색하고 있다.",
                "chunks": [
                    _c("기후 변화로 인해", "gi-hu byeon-hwa-ro i-nae", "due to climate change", "気候変動により", "c1"),
                    _c("극단적인 폭염과 폭우가 잦아지면서", "geuk-ttan-jeo-gin po-gyeom-gwa po-gu-ga ja-ja-ji-myeon-seo", "as extreme heatwaves & downpours grow frequent", "極端な猛暑と豪雨が頻発するにつれ", "c2"),
                    _c("전 세계 도시들이", "jeon se-gye do-si-deu-ri", "cities worldwide", "世界中の都市が", "c3"),
                    _c("새로운 대안을 모색하고 있다.", "sae-ro-un dae-a-neul mo-sae-ka-go it-tta.", "are exploring new alternatives", "新たな代案を模索している", "c4"),
                ],
            },
            {
                "full_ko": "단기적인 비용 부담에도 불구하고 녹지 공간을 확충하고 대중교통을 강화하는 정책이야말로 지속 가능한 미래를 여는 열쇠라 할 수 있다.",
                "chunks": [
                    _c("단기적인 비용 부담에도 불구하고", "dan-gi-jeo-gin bi-yong bu-da-me-do bul-gu-ha-go", "despite short-term cost burdens", "短期的な費用負担にもかかわらず", "c1"),
                    _c("녹지 공간을 확충하고 대중교통을 강화하는 정책이야말로", "nok-jji gong-ga-neul hwak-chung-ha-go dae-jung-gyo-tong-eul gang-hwa-ha-neun jeong-chae-gi-ya-mal-lo", "policies expanding green space & strengthening transit are truly", "緑地拡充と公共交通強化の政策こそ", "c2"),
                    _c("지속 가능한 미래를 여는 열쇠라 할 수 있다.", "ji-sok ga-neung-han mi-rae-reul yeo-neun yeol-ssoe-ra hal su it-tta.", "can be called the key to opening a sustainable future", "持続可能な未来を開く鍵と言える", "c3"),
                ],
            },
        ],
        "full_translation_en": "Due to climate change, as extreme heatwaves and downpours become more frequent, cities around the world are exploring new alternatives. Despite short-term cost burdens, policies that expand green spaces and strengthen public transit are truly the key to opening a sustainable future.",
        "full_translation_zh": "由于气候变化，极端酷暑和暴雨日益频繁，世界各地的城市都在探索新的替代方案。尽管短期内存在成本负担，但扩充绿地空间、加强公共交通的政策才是开启可持续未来的关键。",
        "key_notes": [
            "Classic TOPIK 6 expressions: -(으)로 인해, -에도 불구하고, -(이)야말로 (こそ!), 대안을 모색하다 (代案を模索する).",
        ],
    },
]
