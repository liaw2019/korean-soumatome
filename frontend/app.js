const state = {
  content: null,
  user: {
    progress: { day: [], reading: [], hangul: [] },
    bookmarks: [],
    preferences: {
      current_day: "t2-w3-d1",
      show_romanization: "true",
      show_jp_cn: "true",
      tts_rate: "0.85",
    },
  },
  activeTab: "soumatome",
  activeLevelId: "topik2",
  activeDayId: "t2-w3-d1",
  activeReadingLevel: "all",
  activeReadingId: "r-t2-subway",
  readingTestMode: false,
  atlasSearch: "",
  atlasLevelFilter: "all",
  atlasCatFilter: "all",
  vocabLevel: "topik2",
  vocabCat: "all",
  resourceCat: "all",
  hangulQuizItem: null,
};

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => el.classList.remove("show"), 2200);
}

// Native Korean Audio Engine: Google Translate Korean TTS (with verified ko-KR fallback ONLY)
let currentAudio = null;
let audioQueueId = 0;

function splitForTts(text, maxLen = 160) {
  const cleaned = String(text || "").replace(/\s+/g, " ").trim();
  if (!cleaned) return [];
  if (cleaned.length <= maxLen) return [cleaned];
  const sentences = cleaned.split(/(?<=[.!?])\s+/);
  const chunks = [];
  for (const s of sentences) {
    if (s.length <= maxLen) {
      chunks.push(s);
    } else {
      for (let i = 0; i < s.length; i += maxLen) {
        chunks.push(s.slice(i, i + maxLen));
      }
    }
  }
  return chunks.filter(Boolean);
}

function stopAudio() {
  audioQueueId++;
  if (currentAudio) {
    currentAudio.pause();
    currentAudio = null;
  }
  if ("speechSynthesis" in window) window.speechSynthesis.cancel();
}

function fallbackKoreanSpeech(text, rate) {
  if (!("speechSynthesis" in window)) return;
  const voices = window.speechSynthesis.getVoices();
  const koVoice = voices.find((v) => v.lang && v.lang.toLowerCase().startsWith("ko"));
  if (!koVoice) {
    showToast("No Korean voice available offline.");
    return;
  }
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = "ko-KR";
  utter.voice = koVoice;
  utter.rate = rate;
  window.speechSynthesis.speak(utter);
}

function speakKorean(text) {
  stopAudio();
  const myId = audioQueueId;
  const rate = parseFloat(state.user.preferences.tts_rate || "0.85");
  const chunks = splitForTts(text);
  if (!chunks.length) return;

  const playNext = (idx) => {
    if (myId !== audioQueueId || idx >= chunks.length) return;
    const chunk = chunks[idx];
    const url = `https://translate.google.com/translate_tts?ie=UTF-8&tl=ko&client=tw-ob&q=${encodeURIComponent(chunk)}`;
    const audio = new Audio(url);
    audio.playbackRate = rate;
    currentAudio = audio;
    audio.onended = () => playNext(idx + 1);
    audio.onerror = () => {
      if (myId !== audioQueueId) return;
      fallbackKoreanSpeech(chunks.slice(idx).join(" "), rate);
    };
    audio.play().catch(() => {
      if (myId !== audioQueueId) return;
      fallbackKoreanSpeech(chunks.slice(idx).join(" "), rate);
    });
  };
  playNext(0);
}

const STORAGE_KEY = "korean_soumatome_state_v1";
let STATIC_MODE = false;

function saveLocalUserState() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state.user));
  } catch (_e) {
    // ignore storage quota errors
  }
}

function loadLocalUserState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw);
    return {
      progress: parsed.progress || { day: [], reading: [], hangul: [] },
      bookmarks: parsed.bookmarks || [],
      preferences: {
        current_day: "t2-w3-d1",
        show_romanization: "true",
        show_jp_cn: "true",
        tts_rate: "0.85",
        ...(parsed.preferences || {}),
      },
    };
  } catch (_e) {
    return null;
  }
}

function downloadAnkiTsv(scope, level) {
  const rows = [];
  const clean = (s) => String(s ?? "").replace(/[\t\r\n]+/g, " ").trim();
  if (scope === "vocab") {
    for (const lvl of state.content.vocab.levels) {
      if (level !== "all" && lvl.id !== level) continue;
      for (const it of lvl.items) {
        rows.push([
          clean(`${it.ko} (${it.romaja})`),
          clean(`${it.en} | Hanja: ${it.hanja} · JP: ${it.jp} | Ex: ${it.ex}`),
          clean(`korean ${lvl.id} hanja-bridge`),
        ].join("\t"));
      }
    }
  } else if (scope === "grammar") {
    for (const lvl of state.content.soumatome.levels) {
      if (level !== "all" && lvl.id !== level) continue;
      for (const wk of lvl.weeks) {
        for (const d of wk.days) {
          for (const g of d.grammar) {
            const exStr = g.examples.slice(0, 2).map((e) => `${e.ko} (${e.en})`).join(" / ");
            rows.push([
              clean(g.pattern),
              clean(`${g.meaning} | ${g.jp_cn} | ${exStr}`),
              clean(`korean grammar ${lvl.id} ${d.id}`),
            ].join("\t"));
          }
        }
      }
    }
  }
  const blob = new Blob([rows.join("\n") + "\n"], { type: "text/tab-separated-values;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `korean-${scope}-${level}-anki.tsv`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
  showToast(`Downloaded korean-${scope}-${level}-anki.tsv`);
}

function bindExportButtons(container) {
  container.querySelectorAll("[data-export-scope]").forEach((btn) => {
    btn.onclick = () => downloadAnkiTsv(btn.dataset.exportScope, btn.dataset.exportLevel);
  });
}

async function apiPost(url, body) {
  if (STATIC_MODE) {
    if (url === "/api/bookmarks") {
      const idx = state.user.bookmarks.findIndex(
        (b) => b.item_type === body.item_type && b.item_id === body.item_id
      );
      if (idx >= 0) {
        saveLocalUserState();
        return { bookmarked: false };
      }
      saveLocalUserState();
      return { bookmarked: true };
    }
    saveLocalUserState();
    return { ok: true };
  }
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`Request failed (${res.status})`);
  return res.json();
}

function applyDisplayPrefs() {
  const showRom = state.user.preferences.show_romanization !== "false";
  const showJpCn = state.user.preferences.show_jp_cn !== "false";
  document.body.classList.toggle("hide-romaja", !showRom);
  document.body.classList.toggle("hide-jpcn", !showJpCn);
  document.getElementById("toggle-romaja").checked = showRom;
  document.getElementById("toggle-jpcn").checked = showJpCn;
  document.getElementById("tts-rate").value = state.user.preferences.tts_rate || "0.85";
}

function getAllDays() {
  const out = [];
  for (const lvl of state.content.soumatome.levels) {
    for (const wk of lvl.weeks) {
      for (const d of wk.days) {
        out.push({ level: lvl, week: wk, day: d });
      }
    }
  }
  return out;
}

function renderProgressStrip() {
  const allDays = getAllDays();
  const doneDays = state.user.progress.day.length;
  const doneReadings = state.user.progress.reading.length;
  const totalReadings = state.content.readings.length;
  const strip = document.getElementById("progress-strip");
  strip.innerHTML = `
    <div class="progress-stats">
      <span class="stat-pill">Soumatome: ${doneDays} / ${allDays.length} days</span>
      <span class="stat-pill">Readings: ${doneReadings} / ${totalReadings} done</span>
      <span class="stat-pill">★ Bookmarks: ${state.user.bookmarks.length}</span>
    </div>
    <button class="beacon-btn" id="jump-sejong3">● Jump to Halfway Sejong 3 (TOPIK 2 · W3 D1)</button>
  `;
  document.getElementById("jump-sejong3").onclick = () => {
    state.activeLevelId = "topik2";
    state.activeDayId = "t2-w3-d1";
    switchTab("soumatome");
    renderSoumatome();
    showToast("Jumped to Halfway Sejong 3!");
  };
}

function switchTab(tabId) {
  state.activeTab = tabId;
  document.querySelectorAll(".nav-pill").forEach((b) => {
    b.classList.toggle("active", b.dataset.tab === tabId);
  });
  document.querySelectorAll(".tab-panel").forEach((p) => {
    p.classList.toggle("active", p.id === `tab-${tabId}`);
  });
}

// ---------------- 1. SOUMATOME TAB ----------------
function renderSoumatome() {
  const root = document.getElementById("tab-soumatome");
  const { pacing_guide, levels } = state.content.soumatome;
  const activeLevel = levels.find((l) => l.id === state.activeLevelId) || levels[0];

  // Ensure activeDayId belongs to activeLevel
  const levelDays = activeLevel.weeks.flatMap((w) => w.days);
  let activeDay = levelDays.find((d) => d.id === state.activeDayId);
  if (!activeDay) {
    activeDay = levelDays[0];
    state.activeDayId = activeDay.id;
  }

  const isDone = state.user.progress.day.includes(activeDay.id);

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>${esc(pacing_guide.title)}</h2>
          <p>${esc(pacing_guide.subtitle)}</p>
        </div>
        <span class="badge accent">● ${esc(pacing_guide.current_beacon.label)}</span>
      </div>
      <p style="margin:0 0 12px; font-size:13px; color:var(--muted);">${esc(pacing_guide.current_beacon.advice)}</p>
      <div class="roadmap-grid">
        ${pacing_guide.tracks
          .map(
            (t) => `
          <div class="track-card ${t.id === state.activeLevelId ? "active" : ""}" data-level="${esc(t.id)}">
            <span class="badge">${esc(t.badge)}</span>
            <h3>${esc(t.title)}</h3>
            <div class="track-meta">${esc(t.textbooks)}</div>
            <div class="track-meta">${esc(t.pace)} · ${esc(t.vocab_target)}</div>
            <div class="track-meta" style="margin-top:6px; color:var(--ink);">${esc(t.goal)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>

    <div class="workbench">
      <aside class="day-sidebar">
        ${activeLevel.weeks
          .map(
            (w) => `
          <div class="week-block">
            <div class="week-title">${esc(w.title)}</div>
            ${w.days
              .map((d) => {
                const done = state.user.progress.day.includes(d.id);
                return `
                  <button class="day-btn ${d.id === activeDay.id ? "active" : ""}" data-day="${esc(d.id)}">
                    <div class="day-btn-top">
                      <span>${esc(d.day_label)}</span>
                      <span>${done ? "✓" : `${d.est_minutes}m`}</span>
                    </div>
                    <div class="day-btn-title">${esc(d.title)}</div>
                  </button>
                `;
              })
              .join("")}
          </div>
        `
          )
          .join("")}
      </aside>

      <article class="card" style="margin-bottom:0;">
        <div class="section-header">
          <div>
            <div style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:6px;">
              <span class="badge">${esc(activeLevel.badge)}</span>
              <span class="badge soft">${esc(activeDay.textbook_ref)}</span>
              <span class="badge soft">~${activeDay.est_minutes} min</span>
              ${activeDay.is_current_day ? '<span class="badge accent">● Your Current Spot</span>' : ""}
            </div>
            <h2>${esc(activeDay.day_label)}: ${esc(activeDay.title)}</h2>
            <p>${esc(activeDay.summary)}</p>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn ${isDone ? "ok" : "primary"}" id="toggle-day-done">
              ${isDone ? "✓ Completed" : "Mark Day Done"}
            </button>
            <button class="btn" data-export-scope="grammar" data-export-level="${esc(activeLevel.id)}">
              ⬇ Anki .tsv
            </button>
          </div>
        </div>

        ${activeDay.grammar
          .map((g) => {
            const bm = state.user.bookmarks.some((b) => b.item_type === "grammar" && b.item_id === g.id);
            return `
            <div class="grammar-card" id="gram-${esc(g.id)}">
              <div class="grammar-top">
                <div>
                  <h3 class="grammar-pattern">${esc(g.pattern)}</h3>
                  <div class="grammar-meaning">${esc(g.meaning)}</div>
                </div>
                <button class="btn" data-bm-id="${esc(g.id)}" data-bm-label="${esc(g.pattern)}">
                  ${bm ? "★ Saved" : "☆ Bookmark"}
                </button>
              </div>
              <div class="meta-row">
                <div class="meta-box"><strong>Form:</strong> ${esc(g.conjugation)}</div>
                <div class="meta-box jpcn jpcn-text"><strong>JP / 中文:</strong> ${esc(g.jp_cn)}</div>
              </div>
              <div class="nuance-note">Note: ${esc(g.nuance)}</div>
              <div class="example-list">
                ${g.examples
                  .map(
                    (ex) => `
                  <div class="example-item">
                    <div>
                      <div class="ex-ko">${esc(ex.ko)}</div>
                      <div class="ex-romaja romaja-text">${esc(ex.romaja)}</div>
                      <div class="ex-en">${esc(ex.en)}</div>
                      <div class="ex-jpcn jpcn-text">${esc(ex.jp_cn)}</div>
                    </div>
                    <button class="audio-btn" data-speak="${esc(ex.ko)}">▶ Listen</button>
                  </div>
                `
                  )
                  .join("")}
              </div>
            </div>
          `;
          })
          .join("")}

        ${
          activeDay.quiz && activeDay.quiz.length
            ? `
          <div class="quiz-box">
            <h3 style="margin:0 0 10px; font-size:15px;">Quick Spread Check</h3>
            ${activeDay.quiz
              .map(
                (q, qi) => `
              <div class="quiz-q" data-q-index="${qi}">
                <div style="font-weight:600; font-size:14px;">${qi + 1}. ${esc(q.q)}</div>
                <div class="quiz-options">
                  ${q.options
                    .map(
                      (opt, oi) =>
                        `<button class="quiz-opt" data-qi="${qi}" data-oi="${oi}" data-ans="${q.answer}">${esc(opt)}</button>`
                    )
                    .join("")}
                </div>
                <div class="quiz-explain" id="qexp-${qi}" style="display:none;">Tip: ${esc(q.explain)}</div>
              </div>
            `
              )
              .join("")}
          </div>
        `
            : ""
        }
      </article>
    </div>
  `;

  root.querySelectorAll(".track-card").forEach((el) => {
    el.onclick = () => {
      state.activeLevelId = el.dataset.level;
      renderSoumatome();
    };
  });

  root.querySelectorAll(".day-btn").forEach((el) => {
    el.onclick = () => {
      state.activeDayId = el.dataset.day;
      renderSoumatome();
    };
  });

  document.getElementById("toggle-day-done").onclick = async () => {
    const next = !isDone;
    await apiPost("/api/progress", { item_type: "day", item_id: activeDay.id, completed: next });
    if (next) state.user.progress.day.push(activeDay.id);
    else state.user.progress.day = state.user.progress.day.filter((x) => x !== activeDay.id);
    if (STATIC_MODE) saveLocalUserState();
    renderProgressStrip();
    renderSoumatome();
    showToast(next ? "Day marked complete!" : "Day unmarked.");
  };

  root.querySelectorAll("[data-bm-id]").forEach((btn) => {
    btn.onclick = async () => {
      const res = await apiPost("/api/bookmarks", {
        item_type: "grammar",
        item_id: btn.dataset.bmId,
        label: btn.dataset.bmLabel,
      });
      if (res.bookmarked) {
        state.user.bookmarks.unshift({ item_type: "grammar", item_id: btn.dataset.bmId, label: btn.dataset.bmLabel });
      } else {
        state.user.bookmarks = state.user.bookmarks.filter(
          (b) => !(b.item_type === "grammar" && b.item_id === btn.dataset.bmId)
        );
      }
      if (STATIC_MODE) saveLocalUserState();
      renderProgressStrip();
      renderSoumatome();
    };
  });

  root.querySelectorAll(".quiz-opt").forEach((optBtn) => {
    optBtn.onclick = () => {
      const qi = optBtn.dataset.qi;
      const oi = Number(optBtn.dataset.oi);
      const ans = Number(optBtn.dataset.ans);
      const container = optBtn.closest(".quiz-q");
      container.querySelectorAll(".quiz-opt").forEach((b) => b.classList.remove("correct", "wrong"));
      optBtn.classList.add(oi === ans ? "correct" : "wrong");
      document.getElementById(`qexp-${qi}`).style.display = "block";
    };
  });

  bindAudioButtons(root);
  bindExportButtons(root);
}

// ---------------- 2. READING STUDIO TAB ----------------
function renderReading() {
  const root = document.getElementById("tab-reading");
  const allReadings = state.content.readings;
  const filtered =
    state.activeReadingLevel === "all"
      ? allReadings
      : allReadings.filter((r) => r.level === state.activeReadingLevel);

  let current = filtered.find((r) => r.id === state.activeReadingId) || filtered[0];
  state.activeReadingId = current.id;
  const isDone = state.user.progress.reading.includes(current.id);
  const fullPassageKo = current.sentences.map((s) => s.full_ko).join(" ");

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>Interlinear Reading Studio</h2>
          <p>Tap any highlighted Korean chunk to hear it aloud. Toggle Romaja, JP/中文, or Reading Test Mode (blur glosses &amp; tap to peek!).</p>
        </div>
        <div class="pill-row">
          ${[
            ["all", "All Levels"],
            ["topik1", "TOPIK 1"],
            ["topik2", "TOPIK 2"],
            ["topik3", "TOPIK 3"],
            ["topik4", "TOPIK 4"],
            ["topik56", "TOPIK 5–6"],
          ]
            .map(
              ([id, label]) =>
                `<button class="filter-pill ${state.activeReadingLevel === id ? "active" : ""}" data-rlevel="${id}">${label}</button>`
            )
            .join("")}
        </div>
      </div>

      <div class="pill-row">
        ${filtered
          .map((r) => {
            const done = state.user.progress.reading.includes(r.id);
            return `<button class="filter-pill ${r.id === current.id ? "active" : ""}" data-rid="${esc(r.id)}">
              ${done ? "✓ " : ""}${esc(r.title_ko)} · ${esc(r.badge)}
            </button>`;
          })
          .join("")}
      </div>
    </div>

    <div class="reading-sheet ${state.readingTestMode ? "test-mode" : ""}" id="reading-sheet">
      <div class="reading-toolbar">
        <div>
          <div style="display:flex; gap:6px; flex-wrap:wrap; margin-bottom:6px;">
            <span class="badge">${esc(current.badge)}</span>
            <span class="badge soft">${esc(current.source_tag)}</span>
          </div>
          <h2 style="margin:0; font-size:24px;">${esc(current.title_ko)}</h2>
          <div style="font-size:14px; color:var(--muted);">${esc(current.title_en)}</div>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn primary" id="read-full-audio">▶ Read Full Passage</button>
          <button class="btn" id="stop-full-audio">■ Stop</button>
          <button class="btn ${state.readingTestMode ? "primary" : ""}" id="toggle-test-mode">
            ${state.readingTestMode ? "Show All Glosses" : "Reading Test Mode"}
          </button>
          <button class="btn ${isDone ? "ok" : ""}" id="toggle-reading-done">
            ${isDone ? "✓ Read" : "Mark as Read"}
          </button>
        </div>
      </div>

      ${current.sentences
        .map(
          (s, si) => `
        <div class="sentence-block">
          <div class="sentence-head">
            <span style="font-size:11.5px; color:var(--muted); font-weight:700;">Sentence ${si + 1}</span>
            <button class="audio-btn" data-speak="${esc(s.full_ko)}">▶ Sentence</button>
          </div>
          <div class="chunk-flow">
            ${s.chunks
              .map(
                (c) => `
              <div class="chunk-unit tone-${esc(c.tone)}" data-chunk-speak="${esc(c.ko)}">
                <span class="chunk-ko">${esc(c.ko)}</span>
                <span class="chunk-romaja romaja-text">${esc(c.romaja)}</span>
                <span class="chunk-gloss">${esc(c.en)}</span>
                <span class="chunk-jpcn jpcn-text">${esc(c.jp_cn)}</span>
              </div>
            `
              )
              .join("")}
          </div>
        </div>
      `
        )
        .join("")}

      <div class="translation-box">
        <div style="font-weight:700; margin-bottom:4px;">Natural Translation</div>
        <div>${esc(current.full_translation_en)}</div>
        <div class="jpcn-text" style="margin-top:8px; color:var(--muted);">${esc(current.full_translation_zh)}</div>
      </div>

      <div style="margin-top:14px;">
        <div style="font-weight:700; font-size:13.5px; margin-bottom:6px;">Key Grammar &amp; Cognate Notes</div>
        <ul style="margin:0; padding-left:18px; font-size:13.5px; color:var(--ink);">
          ${current.key_notes.map((n) => `<li style="margin-bottom:4px;">${esc(n)}</li>`).join("")}
        </ul>
      </div>
    </div>
  `;

  root.querySelectorAll("[data-rlevel]").forEach((b) => {
    b.onclick = () => {
      state.activeReadingLevel = b.dataset.rlevel;
      renderReading();
    };
  });

  root.querySelectorAll("[data-rid]").forEach((b) => {
    b.onclick = () => {
      stopAudio();
      state.activeReadingId = b.dataset.rid;
      renderReading();
    };
  });

  document.getElementById("read-full-audio").onclick = () => speakKorean(fullPassageKo);
  document.getElementById("stop-full-audio").onclick = () => stopAudio();

  document.getElementById("toggle-test-mode").onclick = () => {
    state.readingTestMode = !state.readingTestMode;
    renderReading();
  };

  document.getElementById("toggle-reading-done").onclick = async () => {
    const next = !isDone;
    await apiPost("/api/progress", { item_type: "reading", item_id: current.id, completed: next });
    if (next) state.user.progress.reading.push(current.id);
    else state.user.progress.reading = state.user.progress.reading.filter((x) => x !== current.id);
    if (STATIC_MODE) saveLocalUserState();
    renderProgressStrip();
    renderReading();
    showToast(next ? "Passage marked read!" : "Passage unmarked.");
  };

  root.querySelectorAll(".chunk-unit").forEach((unit) => {
    unit.onclick = () => {
      unit.classList.toggle("revealed");
      speakKorean(unit.dataset.chunkSpeak);
    };
  });

  bindAudioButtons(root);
}

// ---------------- 3. HANGUL MNEMONIC LAB ----------------
function renderHangul() {
  const root = document.getElementById("tab-hangul");
  const h = state.content.hangul;
  const allTiles = [...h.basic_consonants, ...h.tense_consonants, ...h.basic_vowels, ...h.compound_vowels];
  if (!state.hangulQuizItem) {
    state.hangulQuizItem = allTiles[Math.floor(Math.random() * allTiles.length)];
  }
  const qItem = state.hangulQuizItem;

  const renderTileGroup = (title, items) => `
    <div class="card">
      <h3 style="margin:0 0 10px; font-size:16px;">${esc(title)} <span style="font-size:12px; color:var(--muted); font-weight:400;">(tap any card to hear)</span></h3>
      <div class="hangul-grid">
        ${items
          .map(
            (it) => `
          <div class="hangul-tile" data-speak="${esc(it.sample)}">
            <div class="hangul-top">
              <span class="hangul-glyph">${esc(it.char)}</span>
              <span class="hangul-sound">${esc(it.sound)}</span>
            </div>
            <div class="hangul-name">${esc(it.name)} · Ex: <strong>${esc(it.sample)}</strong> <span class="romaja-text">(${esc(it.sample_romaja)})</span></div>
            <div class="hangul-mnemonic">${esc(it.mnemonic)}</div>
            <div class="hangul-jpcn jpcn-text">${esc(it.jp_cn)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>
  `;

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>${esc(h.overview.title)}</h2>
          <p>${esc(h.overview.subtitle)}</p>
        </div>
      </div>
      <div class="nuance-note" style="margin-bottom:14px;">Tip: ${esc(h.overview.tip)}</div>

      <div class="quiz-box" style="margin-top:0; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
        <div>
          <div style="font-size:12px; font-weight:700; color:var(--muted);">5-SECOND HANGUL RECALL DRILL</div>
          <div style="display:flex; align-items:center; gap:14px; margin-top:6px;">
            <span style="font-size:44px; font-weight:800; color:var(--primary); line-height:1;">${esc(qItem.char)}</span>
            <div id="hq-answer" style="display:none; font-size:13.5px;">
              <strong>${esc(qItem.sound)}</strong> (${esc(qItem.name)}) — ${esc(qItem.mnemonic)}
            </div>
          </div>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn" id="hq-listen">▶ Hear</button>
          <button class="btn primary" id="hq-reveal">Reveal Mnemonic</button>
          <button class="btn" id="hq-next">Next Letter →</button>
        </div>
      </div>
    </div>

    ${renderTileGroup("14 Basic Consonants (기본 자음)", h.basic_consonants)}
    ${renderTileGroup("5 Tense / Double Consonants (쌍자음 · Like JP っ)", h.tense_consonants)}
    ${renderTileGroup("10 Basic Vowels (기본 모음)", h.basic_vowels)}
    ${renderTileGroup("11 Compound Vowels (복합 모음)", h.compound_vowels)}

    <div class="card">
      <h3 style="margin:0 0 10px;">7-Sound Batchim Reduction (받침 대표음)</h3>
      <div class="table-wrap">
        <table class="clean-table">
          <thead>
            <tr><th>Final Letters</th><th>Pronounced As</th><th>Examples</th><th>Reading Tip</th></tr>
          </thead>
          <tbody>
            ${h.batchim_rules
              .map(
                (r) => `
              <tr>
                <td><strong>${esc(r.group)}</strong></td>
                <td>${esc(r.final_sound)}</td>
                <td>${esc(r.example)} → <strong>${esc(r.pronunciation)}</strong></td>
                <td>${esc(r.tip)}</td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">6 Essential Reading Sound-Change Rules (발음 변화)</h3>
      <div class="roadmap-grid">
        ${h.sound_changes
          .map(
            (sc) => `
          <div class="grammar-card" style="margin-bottom:0;">
            <div style="font-weight:800; color:var(--primary);">${esc(sc.name)}</div>
            <div style="font-size:13px; font-weight:600; margin:4px 0 8px;">${esc(sc.rule)}</div>
            ${sc.examples
              .map(
                (ex) => `
              <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; padding:4px 0; border-bottom:1px dashed var(--border); font-size:13px;">
                <span><strong>${esc(ex.written)}</strong> → [${esc(ex.spoken)}] <span class="romaja-text" style="color:var(--primary);">(${esc(ex.romaja)})</span> · ${esc(ex.meaning)}</span>
                <button class="audio-btn" data-speak="${esc(ex.written)}">▶</button>
              </div>
            `
              )
              .join("")}
            <div style="font-size:12px; color:var(--muted); margin-top:8px;">Tip: ${esc(sc.why)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>
  `;

  document.getElementById("hq-listen").onclick = () => speakKorean(qItem.sample);
  document.getElementById("hq-reveal").onclick = () => {
    document.getElementById("hq-answer").style.display = "block";
    speakKorean(qItem.sample);
  };
  document.getElementById("hq-next").onclick = () => {
    state.hangulQuizItem = allTiles[Math.floor(Math.random() * allTiles.length)];
    renderHangul();
  };

  bindAudioButtons(root);
}

// ---------------- 4. CHEAT-SHEET ATLAS TAB ----------------
function renderAtlas() {
  const root = document.getElementById("tab-atlas");
  const a = state.content.atlas;
  const q = state.atlasSearch.trim().toLowerCase();
  const categories = ["all", ...Array.from(new Set(state.content.grammar_index.map((g) => g.category || "General")))];

  const filteredGrammar = state.content.grammar_index.filter((g) => {
    const matchLevel = state.atlasLevelFilter === "all" || g.level_id === state.atlasLevelFilter;
    const matchCat = state.atlasCatFilter === "all" || (g.category || "General") === state.atlasCatFilter;
    const matchSearch =
      !q ||
      g.pattern.toLowerCase().includes(q) ||
      g.meaning.toLowerCase().includes(q) ||
      g.jp_cn.toLowerCase().includes(q) ||
      (g.category || "").toLowerCase().includes(q);
    return matchLevel && matchCat && matchSearch;
  });

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>Shin Kanzen Master · Grammar Matrix (${state.content.grammar_index.length} Patterns)</h2>
          <p>Filter by TOPIK level or function category, or search in English, Korean, Japanese (e.g. しか, ほど), or Chinese. Tap any card to jump to its lesson.</p>
        </div>
        <input class="search-input" id="atlas-search" type="search" placeholder="Search grammar (e.g. 밖에, しか, 거든요, cause)..." value="${esc(state.atlasSearch)}" />
      </div>

      <div class="pill-row" style="margin-bottom:8px;">
        ${[
          ["all", "All Levels"],
          ["topik1", "TOPIK 1"],
          ["topik2", "TOPIK 2"],
          ["topik3", "TOPIK 3"],
          ["topik4", "TOPIK 4"],
          ["topik56", "TOPIK 5–6"],
        ]
          .map(
            ([id, label]) =>
              `<button class="filter-pill ${state.atlasLevelFilter === id ? "active" : ""}" data-alvl="${id}">${label}</button>`
          )
          .join("")}
      </div>

      <div class="pill-row" style="margin-bottom:14px;">
        ${categories
          .map(
            (cat) =>
              `<button class="filter-pill ${state.atlasCatFilter === cat ? "active" : ""}" data-acat="${esc(cat)}">${cat === "all" ? "All Categories" : esc(cat)}</button>`
          )
          .join("")}
      </div>

      <h3 style="margin:0 0 10px; font-size:15px;">Showing ${filteredGrammar.length} of ${state.content.grammar_index.length} grammar points</h3>
      <div class="atlas-grid-6" style="grid-template-columns: repeat(auto-fill, minmax(235px, 1fr));">
        ${filteredGrammar
          .map(
            (g) => `
          <div class="atlas-cell" data-jump-level="${esc(g.level_id)}" data-jump-day="${esc(g.day_id)}">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:4px; margin-bottom:5px;">
              <span class="badge soft">${esc(g.level_badge)} · ${esc(g.category || "General")}</span>
              <span style="font-size:11px; color:var(--muted);">${esc(g.day_label.split("·")[0].trim())}</span>
            </div>
            <div class="atlas-ko" style="font-size:14.5px;">${esc(g.pattern)}</div>
            <div class="atlas-en">${esc(g.meaning)}</div>
            <div class="atlas-sub jpcn-text">${esc(g.jp_cn)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">Question Words (의문사)</h3>
      <div class="atlas-grid-6">
        ${a.question_words
          .map(
            (w) => `
          <div class="atlas-cell" data-speak="${esc(w.ex)}">
            <div class="atlas-ko">${esc(w.ko)}</div>
            <div class="atlas-sub romaja-text">${esc(w.romaja)}</div>
            <div class="atlas-en">${esc(w.en)}</div>
            <div class="atlas-sub jpcn-text">${esc(w.jp_cn)}</div>
            <div class="atlas-sub" style="margin-top:4px; color:var(--primary);">▶ ${esc(w.ex)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">Frequency &amp; Degree Adverbs (정도 부사 · 100% → 0%)</h3>
      <div class="atlas-grid-6">
        ${a.frequency_adverbs
          .map(
            (f) => `
          <div class="atlas-cell" data-speak="${esc(f.ex)}">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span class="atlas-ko">${esc(f.ko)}</span>
              <span class="badge soft">${f.pct}%</span>
            </div>
            <div class="freq-bar-track"><div class="freq-bar-fill" style="width:${f.pct}%;"></div></div>
            <div class="atlas-en">${esc(f.en)}</div>
            <div class="atlas-sub jpcn-text">${esc(f.jp_cn)}</div>
            <div class="atlas-sub" style="margin-top:4px; color:var(--primary);">▶ ${esc(f.ex)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">Pronouns &amp; Contractions (인칭 대명사)</h3>
      <div class="atlas-grid-6">
        ${a.pronouns
          .map(
            (p) => `
          <div class="atlas-cell" data-speak="${esc(p.ko.split("/")[0].trim())}">
            <div class="atlas-ko">${esc(p.ko)}</div>
            <div class="atlas-sub romaja-text">${esc(p.romaja)}</div>
            <div class="atlas-en">${esc(p.en)}</div>
            <div class="atlas-sub jpcn-text">${esc(p.jp_cn)}</div>
          </div>
        `
          )
          .join("")}
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">36 Core Verbs + Irregular Flags (핵심 동사)</h3>
      <div class="atlas-grid-6">
        ${a.core_verbs
          .map(
            (v) => `
          <div class="atlas-cell" data-speak="${esc(v.ko)}">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span class="atlas-ko">${esc(v.ko)}</span>
              ${v.irreg ? `<span class="badge accent">${esc(v.irreg)}</span>` : ""}
            </div>
            <div class="atlas-sub romaja-text">${esc(v.romaja)}</div>
            <div class="atlas-en">${esc(v.en)}</div>
            <div class="atlas-sub jpcn-text">${esc(v.jp_cn)}</div>
          </div>
        `
          )
          .join("")}
      </div>

      <h4 style="margin:18px 0 8px;">Irregular Conjugation Quick-Reference (불규칙 활용)</h4>
      <div class="table-wrap">
        <table class="clean-table">
          <thead><tr><th>Type</th><th>Rule</th><th>Examples</th><th>Regular Exceptions</th></tr></thead>
          <tbody>
            ${a.irregular_summary
              .map(
                (ir) => `
              <tr>
                <td><strong>${esc(ir.type)}</strong></td>
                <td>${esc(ir.rule)}</td>
                <td>${esc(ir.examples)}</td>
                <td style="color:var(--muted);">${esc(ir.exceptions)}</td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h3 style="margin:0 0 10px;">Conjunctions &amp; Connectors (접속사)</h3>
      ${a.conjunctions
        .map(
          (grp) => `
        <div style="margin-bottom:14px;">
          <div class="week-title">${esc(grp.group)}</div>
          <div class="atlas-grid-6">
            ${grp.items
              .map(
                (c) => `
              <div class="atlas-cell" data-speak="${esc(c.ko.split("/")[0].trim())}">
                <div class="atlas-ko">${esc(c.ko)}</div>
                <div class="atlas-sub romaja-text">${esc(c.romaja)}</div>
                <div class="atlas-en">${esc(c.en)}</div>
                <div class="atlas-sub jpcn-text">${esc(c.jp_cn)}</div>
              </div>
            `
              )
              .join("")}
          </div>
        </div>
      `
        )
        .join("")}
    </div>
  `;

  const searchEl = document.getElementById("atlas-search");
  searchEl.oninput = (e) => {
    state.atlasSearch = e.target.value;
    renderAtlas();
    const nextInput = document.getElementById("atlas-search");
    nextInput.focus();
    nextInput.setSelectionRange(nextInput.value.length, nextInput.value.length);
  };

  root.querySelectorAll("[data-alvl]").forEach((b) => {
    b.onclick = () => {
      state.atlasLevelFilter = b.dataset.alvl;
      renderAtlas();
    };
  });

  root.querySelectorAll("[data-acat]").forEach((b) => {
    b.onclick = () => {
      state.atlasCatFilter = b.dataset.acat;
      renderAtlas();
    };
  });

  root.querySelectorAll("[data-jump-day]").forEach((el) => {
    el.onclick = () => {
      state.activeLevelId = el.dataset.jumpLevel;
      state.activeDayId = el.dataset.jumpDay;
      switchTab("soumatome");
      renderSoumatome();
    };
  });

  bindAudioButtons(root);
}

// ---------------- 5. VOCAB & ANKI BRIDGE TAB ----------------
function renderVocab() {
  const root = document.getElementById("tab-vocab");
  const v = state.content.vocab;
  const activeLvl = v.levels.find((l) => l.id === state.vocabLevel) || v.levels[0];
  const cats = ["all", ...Array.from(new Set(activeLvl.items.map((it) => it.cat || "General")))];
  const visibleItems =
    state.vocabCat === "all"
      ? activeLvl.items
      : activeLvl.items.filter((it) => (it.cat || "General") === state.vocabCat);

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>TOPIK 1–6 Vocab &amp; Hanja/Japanese Bridge</h2>
          <p>${esc(v.intro)}</p>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn primary" data-export-scope="vocab" data-export-level="${esc(activeLvl.id)}">
            ⬇ Export ${esc(activeLvl.badge)} Vocab (.tsv)
          </button>
          <button class="btn" data-export-scope="vocab" data-export-level="all">
            ⬇ All TOPIK 1–6 Vocab (.tsv)
          </button>
        </div>
      </div>

      <div class="pill-row" style="margin-bottom:8px;">
        ${v.levels
          .map(
            (l) =>
              `<button class="filter-pill ${l.id === activeLvl.id ? "active" : ""}" data-vlvl="${esc(l.id)}">${esc(l.badge)}</button>`
          )
          .join("")}
      </div>

      <div class="pill-row" style="margin-bottom:14px;">
        ${cats
          .map(
            (c) =>
              `<button class="filter-pill ${state.vocabCat === c ? "active" : ""}" data-vcat="${esc(c)}">${c === "all" ? "All Categories" : esc(c)}</button>`
          )
          .join("")}
      </div>

      <div class="table-wrap">
        <table class="clean-table">
          <thead>
            <tr>
              <th>Category</th>
              <th>Korean</th>
              <th>English</th>
              <th class="jpcn-text">Hanja · 日本語</th>
              <th>Example Sentence</th>
              <th>Audio</th>
            </tr>
          </thead>
          <tbody>
            ${visibleItems
              .map(
                (it) => `
              <tr>
                <td><span class="badge soft">${esc(it.cat || "Core")}</span></td>
                <td>
                  <strong style="font-size:15px; color:var(--primary);">${esc(it.ko)}</strong>
                  <div class="romaja-text" style="font-size:11.5px; color:var(--muted);">${esc(it.romaja)}</div>
                </td>
                <td>${esc(it.en)}</td>
                <td class="jpcn-text"><strong>${esc(it.hanja)}</strong> · ${esc(it.jp)}</td>
                <td>${esc(it.ex)}</td>
                <td><button class="audio-btn" data-speak="${esc(it.ko)}. ${esc(it.ex)}">▶</button></td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>
    </div>
  `;

  root.querySelectorAll("[data-vlvl]").forEach((b) => {
    b.onclick = () => {
      state.vocabLevel = b.dataset.vlvl;
      state.vocabCat = "all";
      renderVocab();
    };
  });

  root.querySelectorAll("[data-vcat]").forEach((b) => {
    b.onclick = () => {
      state.vocabCat = b.dataset.vcat;
      renderVocab();
    };
  });

  bindAudioButtons(root);
  bindExportButtons(root);
}

// ---------------- 6. CURATED RESOURCES TAB ----------------
function renderResources() {
  const root = document.getElementById("tab-resources");
  const r = state.content.resources;
  if (!r) return;
  const cats = ["all", ...Array.from(new Set(r.items.map((it) => it.category)))];
  const visible =
    state.resourceCat === "all"
      ? r.items
      : r.items.filter((it) => it.category === state.resourceCat);

  root.innerHTML = `
    <div class="card">
      <div class="section-header">
        <div>
          <h2>${esc(r.title)}</h2>
          <p>${esc(r.subtitle)}</p>
        </div>
      </div>

      <div class="pill-row" style="margin-bottom:16px;">
        ${cats
          .map(
            (c) =>
              `<button class="filter-pill ${state.resourceCat === c ? "active" : ""}" data-rescat="${esc(c)}">${c === "all" ? "All Resources" : esc(c)}</button>`
          )
          .join("")}
      </div>

      <div class="roadmap-grid" style="grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));">
        ${visible
          .map(
            (it) => `
          <a href="${esc(it.url)}" target="_blank" rel="noopener noreferrer" class="track-card" style="text-decoration:none; color:inherit; display:flex; flex-direction:column; justify-content:space-between; gap:10px;">
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;">
                <span class="badge">${esc(it.category)}</span>
                <span class="badge soft">${esc(it.badge)}</span>
              </div>
              <h3 style="margin:10px 0 4px; color:var(--primary);">${esc(it.name)} ↗</h3>
              <p style="margin:0; font-size:13px; color:var(--ink);">${esc(it.summary)}</p>
            </div>
            <div style="font-size:12px; color:var(--muted); border-top:1px solid var(--border); padding-top:8px;">
              <strong>Best for:</strong> ${esc(it.best_for)}
            </div>
          </a>
        `
          )
          .join("")}
      </div>
    </div>
  `;

  root.querySelectorAll("[data-rescat]").forEach((b) => {
    b.onclick = () => {
      state.resourceCat = b.dataset.rescat;
      renderResources();
    };
  });
}

function bindAudioButtons(container) {
  container.querySelectorAll("[data-speak]").forEach((el) => {
    el.onclick = (e) => {
      e.stopPropagation();
      speakKorean(el.dataset.speak);
    };
  });
}

async function init() {
  try {
    const contentRes = await fetch("/api/content");
    if (!contentRes.ok) throw new Error("No backend API");
    const stateRes = await fetch("/api/state");
    state.content = await contentRes.json();
    state.user = await stateRes.json();
    STATIC_MODE = false;
  } catch (_err) {
    STATIC_MODE = true;
    const contentRes = await fetch("./content.json?v=5");
    state.content = await contentRes.json();
    const saved = loadLocalUserState();
    if (saved) state.user = saved;
  }

  applyDisplayPrefs();

  document.querySelectorAll(".nav-pill").forEach((btn) => {
    btn.onclick = () => switchTab(btn.dataset.tab);
  });

  document.getElementById("toggle-romaja").onchange = async (e) => {
    const val = e.target.checked ? "true" : "false";
    state.user.preferences.show_romanization = val;
    applyDisplayPrefs();
    await apiPost("/api/preferences", { key: "show_romanization", value: val });
  };

  document.getElementById("toggle-jpcn").onchange = async (e) => {
    const val = e.target.checked ? "true" : "false";
    state.user.preferences.show_jp_cn = val;
    applyDisplayPrefs();
    await apiPost("/api/preferences", { key: "show_jp_cn", value: val });
  };

  document.getElementById("tts-rate").onchange = async (e) => {
    state.user.preferences.tts_rate = e.target.value;
    await apiPost("/api/preferences", { key: "tts_rate", value: e.target.value });
    showToast(`Korean audio speed: ${e.target.value}×`);
  };

  const savedTheme = localStorage.getItem("korean_soumatome_theme");
  if (savedTheme === "dark") document.body.classList.add("dark");
  const themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    themeBtn.onclick = () => {
      const isDark = document.body.classList.toggle("dark");
      localStorage.setItem("korean_soumatome_theme", isDark ? "dark" : "light");
    };
  }

  renderProgressStrip();
  renderSoumatome();
  renderReading();
  renderHangul();
  renderAtlas();
  renderVocab();
  renderResources();
}

init().catch((err) => {
  console.error(err);
  showToast("Failed to load study data.");
});
