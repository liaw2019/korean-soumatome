from __future__ import annotations

VOCAB_DATA = {
    "intro": "You already use Anki for vocab — use this TOPIK Cognate Explorer to spot free Hanja/Japanese sound-alikes and export any level directly to Anki (.tsv)!",
    "levels": [
        {
            "id": "topik1",
            "badge": "TOPIK 1",
            "title": "TOPIK 1 High-Yield & Hanja/JP Shortcuts",
            "items": [
                {"ko": "약속", "romaja": "yak-ssok", "en": "promise / appointment", "hanja": "約束", "jp": "やくそく", "ex": "오늘 친구와 약속이 있어요."},
                {"ko": "준비", "romaja": "jun-bi", "en": "preparation", "hanja": "準備", "jp": "じゅんび", "ex": "여행 준비를 다 했어요."},
                {"ko": "도서관", "romaja": "do-seo-gwan", "en": "library", "hanja": "図書館", "jp": "としょかん", "ex": "도서관에서 책을 빌렸어요."},
                {"ko": "가족", "romaja": "ga-jok", "en": "family", "hanja": "家族", "jp": "かぞく", "ex": "가족과 함께 저녁을 먹어요."},
                {"ko": "시간", "romaja": "si-gan", "en": "time / hour", "hanja": "時間", "jp": "じかん", "ex": "주말에 시간이 있어요?"},
                {"ko": "운동", "romaja": "un-dong", "en": "exercise", "hanja": "運動", "jp": "うんどう", "ex": "아침마다 공원에서 운동해요."},
                {"ko": "여행", "romaja": "yeo-haeng", "en": "travel", "hanja": "旅行", "jp": "りょこう", "ex": "혼자 여행하는 것을 좋아해요."},
                {"ko": "기분", "romaja": "gi-bun", "en": "mood / feeling", "hanja": "気分", "jp": "きぶん", "ex": "오늘 기분이 정말 좋아요."},
                {"ko": "편리하다", "romaja": "pyeol-li-ha-da", "en": "convenient", "hanja": "便利", "jp": "べんり", "ex": "서울 지하철은 아주 편리해요."},
                {"ko": "간단하다", "romaja": "gan-da-na-da", "en": "simple", "hanja": "簡単", "jp": "かんたん", "ex": "아침은 간단하게 먹어요."},
            ],
        },
        {
            "id": "topik2",
            "badge": "TOPIK 2",
            "title": "TOPIK 2 (Sejong 2–3 / Vitamin 2) Cognate Boost",
            "items": [
                {"ko": "결혼", "romaja": "gyeol-hon", "en": "marriage", "hanja": "結婚", "jp": "けっこん", "ex": "미래에 결혼하지 않아요."},
                {"ko": "자유", "romaja": "ja-yu", "en": "freedom", "hanja": "自由", "jp": "じゆう", "ex": "나에게 자유를 더 선호해."},
                {"ko": "존중하다", "romaja": "jon-jung-ha-da", "en": "to respect", "hanja": "尊重", "jp": "そんちょう", "ex": "스스로를 존중하고 사랑해요."},
                {"ko": "기대하다", "romaja": "gi-dae-ha-da", "en": "to expect / look forward", "hanja": "期待", "jp": "きたい", "ex": "주말 콘서트를 기대하고 있어요."},
                {"ko": "만족하다", "romaja": "man-jo-ka-da", "en": "to be satisfied", "hanja": "満足", "jp": "まんぞく", "ex": "지금 생활에 만족해요."},
                {"ko": "선택", "romaja": "seon-taek", "en": "choice / selection", "hanja": "選択", "jp": "せんたく", "ex": "모든 사람은 자신의 선택을 해요."},
                {"ko": "연락", "romaja": "yeol-lak", "en": "contact", "hanja": "連絡", "jp": "れんらく", "ex": "도착하면 꼭 연락해 주세요."},
                {"ko": "경험", "romaja": "gyeong-heom", "en": "experience", "hanja": "経験", "jp": "けいけん", "ex": "좋은 경험이 되었어요."},
                {"ko": "관심", "romaja": "gwan-sim", "en": "interest", "hanja": "関心", "jp": "かんしん", "ex": "한국 문화에 관심이 많아요."},
                {"ko": "습관", "romaja": "seup-kkwan", "en": "habit", "hanja": "習慣", "jp": "しゅうかん", "ex": "매일 읽는 습관을 만들었어요."},
            ],
        },
        {
            "id": "topik34",
            "badge": "TOPIK 3–4",
            "title": "TOPIK 3–4 (TOPIK II Reading & Essay Core)",
            "items": [
                {"ko": "현대인", "romaja": "hyeon-dae-in", "en": "modern person", "hanja": "現代人", "jp": "げんだいじん", "ex": "많은 현대인이 수면 부족을 겪어요."},
                {"ko": "영향", "romaja": "yeong-hyang", "en": "influence / impact", "hanja": "影響", "jp": "えいきょう", "ex": "수면은 건강에 큰 영향을 미쳐요."},
                {"ko": "포함하다", "romaja": "po-ham-ha-da", "en": "to include", "hanja": "包含", "jp": "ふくむ(包含)", "ex": "이 가격에 아침 식사가 포함돼요."},
                {"ko": "선호하다", "romaja": "seon-ho-ha-da", "en": "to prefer", "hanja": "選好", "jp": "好む(選好)", "ex": "조용한 카페를 선호해요."},
                {"ko": "단순함", "romaja": "dan-sun-ham", "en": "simplicity", "hanja": "単純", "jp": "たんじゅん", "ex": "혼자서 단순함과 행복을 느껴요."},
                {"ko": "부족하다", "romaja": "bu-jo-ka-da", "en": "to be lacking / insufficient", "hanja": "不足", "jp": "ふそく", "ex": "요즘 잠이 많이 부족해요."},
                {"ko": "집중력", "romaja": "jip-jjung-nyeok", "en": "concentration", "hanja": "集中力", "jp": "しゅうちゅうりょく", "ex": "아침에 집중력이 가장 높아요."},
                {"ko": "변화", "romaja": "byeon-hwa", "en": "change / transformation", "hanja": "変化", "jp": "へんか", "ex": "작은 습관이 큰 변화를 만들어요."},
            ],
        },
    ],
}
