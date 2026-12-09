/**
 * ICPC & Olympic Tin Học Sinh Viên Progress Tracker & Knowledge Hub
 * Specially tailored for DeruckLoveNewTechnology
 * Handles: 7-Week Training Schedule, A2OJ Ladder 16, 137 Hard Forgotten Problems, and Tricks.
 */

// Application State
const state = {
  data: {
    schedule: [],
    ladder16: [],
    old_hard_problems: [],
    tricks: [],
    exercises: [],
    materials: [],
    roadmap_nodes: [],
    knowledge_topics: [],
    accounts: {},
    projects: [],
    stats: {}
  },
  activeTab: "daily", // Default to Daily Contest & Leo Rank (Elo)
  
  // Schedule Filters
  scheduleFilters: {
    week: "ALL",
    type: "ALL"
  },
  completedSchedule: new Set(JSON.parse(localStorage.getItem("cp_completed_schedule") || "[]")),
  completedProblems: new Set(JSON.parse(localStorage.getItem("cp_completed_problems") || "[]")),

  // Ladder 16 Filters
  ladderFilters: {
    status: "ALL", // ALL, REVIEW, UNSOLVED, SOLVED
    diff: "ALL",
    search: ""
  },
  completedLadder: new Set(JSON.parse(localStorage.getItem("cp_completed_ladder") || "[]")),

  // Hard Problems Filters
  hardFilters: {
    topic: "ALL",
    priority: "ALL",
    days: "ALL",
    sortBy: "rating-desc",
    search: ""
  },
  completedHard: new Set(JSON.parse(localStorage.getItem("cp_completed_hard") || "[]")),

  // Exercise Library Filters
  filters: {
    search: "",
    topic: "ALL",
    platform: "ALL",
    difficulty: "ALL",
    sortBy: "rating-desc",
    page: 1,
    pageSize: 30
  },

  // Tricks Filters
  trickFilter: "ALL",
  trickSearch: "",

  expandedTopics: new Set(),
  solvedProblems: new Set(JSON.parse(localStorage.getItem("cp_solved_problems") || "[]")),
  completedRoadmap: new Set(JSON.parse(localStorage.getItem("cp_completed_roadmap") || "[]")),
  dataSource: "checking..."
};

// DOM Elements
const el = {
  syncBadge: document.getElementById("sync-badge"),
  statSolvedCf: document.getElementById("stat-solved-cf"),
  statLadderProgress: document.getElementById("stat-ladder-progress"),
  statHardReview: document.getElementById("stat-hard-review"),
  statScheduleProgress: document.getElementById("stat-schedule-progress"),
  statSchedulePct: document.getElementById("stat-schedule-pct"),
  
  // Containers
  dailyContainer: document.getElementById("daily-container"),
  scheduleContainer: document.getElementById("schedule-container"),
  ladder16Container: document.getElementById("ladder16-container"),
  hardContainer: document.getElementById("hard-container"),
  tricksContainer: document.getElementById("tricks-container"),
  roadmapContainer: document.getElementById("roadmap-container"),
  exercisesContainer: document.getElementById("exercises-container"),
  statsContainer: document.getElementById("stats-container"),
  
  // Filters for exercises
  searchInput: document.getElementById("search-input"),
  platformSelect: document.getElementById("platform-select"),
  difficultySelect: document.getElementById("difficulty-select"),
  sortSelect: document.getElementById("sort-select"),
  topicChipsContainer: document.getElementById("topic-chips"),
  paginationContainer: document.getElementById("pagination-container"),
  problemCountText: document.getElementById("problem-count-text")
};

// ==========================================
// DATA INITIALIZATION & DUAL FETCHING
// ==========================================
async function initApp() {
  setupEventListeners();

  try {
    showSyncStatus("syncing", "Đang tải dữ liệu...");
    let json = null;
    try {
      const cacheBuster = `?_t=${Date.now()}`;
      const res = await fetch(`./data/data.json${cacheBuster}`, {
        cache: "no-store",
        headers: { "Cache-Control": "no-cache", "Pragma": "no-cache" }
      });
      if (res.ok) {
        json = await res.json();
      }
    } catch (fetchErr) {
      console.warn("[App] fetch(data.json) failed, trying offline window.__CP_DATA__:", fetchErr);
    }

    if (!json && window.__CP_DATA__) {
      json = window.__CP_DATA__;
    }
    if (!json) {
      throw new Error("Không tìm thấy dữ liệu từ data.json hoặc data.js");
    }

    state.data.schedule = json.schedule || [];
    state.data.ladder16 = json.ladder16 || [];
    state.data.old_hard_problems = json.old_hard_problems || [];
    state.data.tricks = json.tricks || [];
    state.data.exercises = json.exercises || [];
    state.data.materials = json.materials || [];
    state.data.roadmap_nodes = json.roadmap_nodes || [];
    state.data.knowledge_topics = json.knowledge_topics || [];
    state.data.accounts = json.accounts || {};
    state.data.projects = json.projects || [];
    state.data.stats = json.stats || {};
    state.dataSource = window.location && window.location.protocol === "file:" ? "offline-bundle" : "static";
    showSyncStatus("live", "🟢 Dữ liệu Đã Cập Nhật");

    // Initialize local solved set
    state.data.exercises.forEach(p => {
      if (p.solved) state.solvedProblems.add(p.id || p.url);
    });

    onDataLoaded();
  } catch (err) {
    console.error("[App] Failed to load data snapshot:", err);
    showSyncStatus("error", "⚠️ Không tải được data.json");
  }
}

function onDataLoaded() {
  updateHeroStats();
  renderTabContent();
  renderExercisesFilters();
}

function updateHeroStats() {
  const stats = state.data.stats || {};
  if (el.statSolvedCf) el.statSolvedCf.textContent = stats.total_cf_solved || 614;
  if (el.statLadderProgress) {
    el.statLadderProgress.textContent = `${stats.ladder16_solved || 70} / ${stats.ladder16_total || 100}`;
  }
  if (el.statHardReview) el.statHardReview.textContent = stats.hard_review_count || 137;
  
  // Schedule problem completion (224 problems across 8 weeks)
  const totalScheduleProbs = state.data.schedule.reduce((acc, d) => acc + (d.problems ? d.problems.length : 1), 0) || 224;
  const completedProbsCount = state.completedProblems.size;
  const pct = Math.round((completedProbsCount / totalScheduleProbs) * 100);
  if (el.statScheduleProgress) el.statScheduleProgress.textContent = `${completedProbsCount} / ${totalScheduleProbs}`;
  if (el.statSchedulePct) el.statSchedulePct.textContent = `${pct}% hoàn thành (Target: 4-5 bài/ngày)`;

  // Dynamic countdowns based on today (2026-10-16)
  const today = new Date("2026-10-16T00:00:00");
  const diffDays = (targetStr) => {
    const target = new Date(targetStr);
    const diffTime = target - today;
    return Math.ceil(diffTime / (1000 * 60 * 60 * 24));
  };

  const elSouth = document.getElementById("countdown-south");
  if (elSouth) {
    const d = diffDays("2026-10-17T00:00:00");
    elSouth.textContent = d <= 0 ? "Hôm nay!" : (d === 1 ? "Ngày mai!" : `${d} Ngày`);
  }

  const elNat = document.getElementById("countdown-national");
  if (elNat) {
    const d = diffDays("2026-11-08T00:00:00");
    elNat.textContent = `${d} Ngày`;
  }

  const elOlp = document.getElementById("countdown-olp");
  if (elOlp) {
    const d = diffDays("2026-12-09T00:00:00");
    elOlp.textContent = `${d} Ngày`;
  }

  const elIcpc = document.getElementById("countdown-icpc");
  if (elIcpc) {
    const d = diffDays("2026-12-11T00:00:00");
    elIcpc.textContent = `${d} Ngày`;
  }
}

function showSyncStatus(type, label) {
  if (!el.syncBadge) return;
  const colors = {
    syncing: "bg-amber-500/10 text-amber-400 border-amber-500/20",
    live: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20",
    static: "bg-indigo-500/10 text-indigo-400 border-indigo-500/20",
    error: "bg-rose-500/10 text-rose-400 border-rose-500/20"
  };
  el.syncBadge.className = `hidden sm:inline-flex items-center px-3 py-1 rounded-full text-xs font-mono border ${colors[type] || colors.static}`;
  el.syncBadge.innerHTML = `<span class="w-2 h-2 mr-2 rounded-full ${type === 'error' ? 'bg-rose-400' : 'bg-emerald-400'} animate-pulse"></span> ${label}`;
}

window.resetCache = async function() {
  try {
    showSyncStatus("syncing", "Làm mới dữ liệu...");
    await initApp();
    showToast("✅ Đã tải dữ liệu mới nhất thành công!");
  } catch (e) {
    console.error("Error during resetCache:", e);
    showToast("⚠️ Có lỗi khi làm mới dữ liệu.", "error");
  }
};

function showToast(message, type = "success") {
  const existing = document.getElementById("app-toast");
  if (existing) existing.remove();

  const toast = document.createElement("div");
  toast.id = "app-toast";
  toast.className = `fixed bottom-6 right-6 z-50 px-4 py-3 rounded-2xl text-xs font-semibold text-white shadow-2xl backdrop-blur-xl border transition-all duration-300 transform translate-y-0 ${
    type === "error" ? "bg-rose-900/90 border-rose-500/50" : "bg-emerald-900/90 border-emerald-500/50"
  }`;
  toast.innerHTML = `<div class="flex items-center gap-2 font-mono"><span>${message}</span></div>`;
  document.body.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transform = "translateY(10px)";
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// ==========================================
// EVENT LISTENERS & TAB MANAGEMENT
// ==========================================
function setupEventListeners() {
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(b => {
        b.classList.remove("active", "text-white");
        b.classList.add("text-slate-400");
      });
      btn.classList.add("active", "text-white");
      btn.classList.remove("text-slate-400");

      state.activeTab = btn.getAttribute("data-tab");
      renderTabContent();
    });
  });

  if (el.searchInput) {
    el.searchInput.addEventListener("input", (e) => {
      state.filters.search = e.target.value.toLowerCase().trim();
      state.filters.page = 1;
      renderExercises();
    });
  }

  if (el.platformSelect) {
    el.platformSelect.addEventListener("change", (e) => {
      state.filters.platform = e.target.value;
      state.filters.page = 1;
      renderExercises();
    });
  }

  if (el.difficultySelect) {
    el.difficultySelect.addEventListener("change", (e) => {
      state.filters.difficulty = e.target.value;
      state.filters.page = 1;
      renderExercises();
    });
  }

  if (el.sortSelect) {
    el.sortSelect.addEventListener("change", (e) => {
      state.filters.sortBy = e.target.value;
      renderExercises();
    });
  }
}

function renderTabContent() {
  const tabs = ["daily", "schedule", "ladder16", "hard", "tricks", "roadmap", "exercises", "stats"];
  tabs.forEach(t => {
    const pane = document.getElementById(`tab-pane-${t}`);
    if (pane) {
      pane.style.display = (state.activeTab === t) ? "block" : "none";
    }
  });

  if (state.activeTab === "daily") renderDailyContest();
  else if (state.activeTab === "schedule") renderSchedule();
  else if (state.activeTab === "ladder16") renderLadder16();
  else if (state.activeTab === "hard") renderHardProblems();
  else if (state.activeTab === "tricks") renderTricks();
  else if (state.activeTab === "roadmap") renderRoadmap();
  else if (state.activeTab === "exercises") renderExercises();
  else if (state.activeTab === "stats") renderStats();
}

// ==========================================
// 📅 TAB 1: LỊCH HUẤN LUYỆN 7 TUẦN (SCHEDULE)
// ==========================================
function renderSchedule() {
  if (!el.scheduleContainer) return;
  const items = state.data.schedule || [];
  if (!items.length) {
    el.scheduleContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải lịch trình huấn luyện...</div>`;
    return;
  }

  // Filter items
  let filtered = items.filter(item => {
    if (state.scheduleFilters.week !== "ALL" && String(item.week_num) !== String(state.scheduleFilters.week)) return false;
    if (state.scheduleFilters.type === "mock" && !item.session_type.includes("MOCK")) return false;
    if (state.scheduleFilters.type === "olp" && !item.session_type.includes("OLP") && !item.session_type.includes("Mini")) return false;
    if (state.scheduleFilters.type === "resolve" && !item.session_type.includes("Re-solve")) return false;
    return true;
  });

  // Calculate overall & week problem progress
  const totalProblems = items.reduce((acc, d) => acc + (d.problems ? d.problems.length : 1), 0);
  const completedProblemsCount = state.completedProblems.size;
  const pct = Math.round((completedProblemsCount / totalProblems) * 100);

  // Group by week
  const weeks = {};
  filtered.forEach(it => {
    if (!weeks[it.week_num]) weeks[it.week_num] = { theme: it.week_theme, days: [] };
    weeks[it.week_num].days.push(it);
  });

  let html = `
    <!-- Top Filter Controls -->
    <div class="glass-card rounded-2xl p-5 mb-6 border border-slate-800">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 class="text-lg font-bold text-white flex items-center gap-2">
            📅 Kế Hoạch 8 Tuần Huấn Luyện Cường Độ Cao (Master 2107)
            <span class="text-xs px-2.5 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-mono">17/10 - 11/12/2026 (Chung kết OLP & ICPC)</span>
          </h2>
          <p class="text-xs text-slate-400 mt-1">
            Mỗi ngày được thiết kế <strong>4 phiên bài tập có mục tiêu rõ ràng</strong> (Speed Warm-up, Core ICPC, OLP Decisive, Mastery Re-solve). Bạn có thể tích checkbox từng bài hoặc tích cả ngày.
          </p>
        </div>
        <div class="flex items-center gap-2">
          <span class="text-xs font-mono text-slate-300">Tiến độ bài tập: <strong class="text-emerald-400 font-bold">${completedProblemsCount}/${totalProblems}</strong> (${pct}%)</span>
        </div>
      </div>

      <!-- Overall Progress Bar -->
      <div class="w-full bg-slate-950 rounded-full h-3 mt-4 border border-slate-800/80 overflow-hidden">
        <div class="bg-gradient-to-r from-indigo-500 via-emerald-500 to-amber-500 h-3 rounded-full transition-all duration-500" style="width: ${pct}%"></div>
      </div>

      <!-- Filter Buttons Row -->
      <div class="flex items-center gap-2 mt-4 overflow-x-auto pb-1 scrollbar-none flex-wrap">
        <span class="text-xs text-slate-500 font-mono mr-1">Lọc Tuần:</span>
        <button onclick="setScheduleWeek('ALL')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.week === 'ALL' ? 'bg-indigo-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">Tất cả</button>
        ${[1,2,3,4,5,6,7,8].map(w => `
          <button onclick="setScheduleWeek('${w}')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.week === String(w) ? 'bg-indigo-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">Tuần ${w}</button>
        `).join('')}

        <span class="text-xs text-slate-500 font-mono ml-3 mr-1">Loại hình:</span>
        <button onclick="setScheduleType('ALL')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.type === 'ALL' ? 'bg-amber-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">Tất cả</button>
        <button onclick="setScheduleType('mock')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.type === 'mock' ? 'bg-rose-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">🔥 Mock Test 5h</button>
        <button onclick="setScheduleType('olp')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.type === 'olp' ? 'bg-violet-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">🏆 OLP Mock</button>
        <button onclick="setScheduleType('resolve')" class="px-3 py-1 rounded-lg text-xs font-medium transition-colors ${state.scheduleFilters.type === 'resolve' ? 'bg-emerald-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}">🧠 Re-solve Bài Cũ</button>
      </div>
    </div>

    <!-- Weeks Timeline Cards -->
    <div class="space-y-6">
  `;

  Object.keys(weeks).forEach(wNum => {
    const w = weeks[wNum];
    const wTotalProbs = w.days.reduce((acc, d) => acc + (d.problems ? d.problems.length : 1), 0);
    const wDoneProbs = w.days.reduce((acc, d) => acc + (d.problems ? d.problems.filter(p => state.completedProblems.has(p.id)).length : 0), 0);
    const wPct = Math.round((wDoneProbs / wTotalProbs) * 100);

    html += `
      <div class="glass-card rounded-2xl p-5 border border-slate-800">
        <!-- Week Header -->
        <div class="flex flex-col sm:flex-row sm:items-center justify-between pb-4 mb-4 border-b border-slate-800/80 gap-2">
          <div>
            <span class="text-xs px-2.5 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-mono font-medium">Tuần ${wNum}</span>
            <h3 class="text-base font-bold text-white mt-1">${w.theme}</h3>
          </div>
          <div class="flex items-center gap-3">
            <span class="text-xs font-mono text-slate-400">${wDoneProbs}/${wTotalProbs} bài AC (${wPct}%)</span>
            <div class="w-24 bg-slate-950 rounded-full h-2 border border-slate-800 overflow-hidden">
              <div class="bg-emerald-500 h-2 rounded-full" style="width: ${wPct}%"></div>
            </div>
          </div>
        </div>

        <!-- Days Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-3 2xl:grid-cols-4 gap-4">
    `;

    w.days.forEach(d => {
      const itemKey = `${d.date}_${d.day_name}`;
      const dayProbs = d.problems || [];
      const dayDoneCount = dayProbs.filter(p => state.completedProblems.has(p.id)).length;
      const isDayDone = (dayProbs.length > 0 && dayDoneCount === dayProbs.length) || state.completedSchedule.has(itemKey);
      const isContestDay = d.session_type.includes("CONTEST") || d.session_type.includes("MOCK");
      const isResolveDay = d.session_type.includes("Re-solve") || d.session_type.includes("UPSOLV");

      let cardBorder = isDayDone ? "border-emerald-500/50 bg-emerald-950/15" : 
        (isContestDay ? "border-rose-500/40 bg-rose-950/10" : 
        (isResolveDay ? "border-amber-500/30 bg-slate-900/80" : "border-slate-800 bg-slate-900/60"));

      html += `
        <div class="rounded-xl border ${cardBorder} p-4 flex flex-col justify-between hover:border-slate-700 transition-all relative">
          <div>
            <!-- Date & Badges -->
            <div class="flex items-center justify-between mb-2">
              <span class="text-xs font-mono text-slate-300 font-bold">${d.date} (${d.day_name})</span>
              <div class="flex items-center gap-1">
                <span class="text-[10px] font-mono px-2 py-0.5 rounded-full ${
                  isContestDay ? 'bg-rose-500/20 text-rose-300 border border-rose-500/30' : 
                  (isResolveDay ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'bg-slate-800 text-slate-300')
                }">${d.session_type}</span>
                <span class="text-[10px] font-mono px-1.5 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-bold">🎯 ${dayProbs.length} bài</span>
              </div>
            </div>

            <!-- Activity Description -->
            <p class="text-xs text-slate-300 mb-3 leading-relaxed font-medium">${d.activity}</p>

            <!-- 4-Problem Interactive List -->
            <div class="space-y-2 mb-3">
              ${dayProbs.map((p, pIdx) => {
                const pKey = p.id || `${itemKey}_p${pIdx}`;
                const isProbDone = state.completedProblems.has(pKey) || isDayDone;
                const slotStr = String(p.slot || "");
                const isContestProb = slotStr.includes("CONTEST") || slotStr.includes("MOCK");
                const isMasteryProb = slotStr.includes("Mastery") || slotStr.includes("Re-solve") || String(p.tag || "").includes("Re-solve");
                const isSpeedProb = slotStr.includes("Speed") || slotStr.includes("Warm-up");

                let badgeColor = isContestProb ? 'bg-rose-500/20 text-rose-300 border-rose-500/30' :
                  (isMasteryProb ? 'bg-amber-500/20 text-amber-300 border-amber-500/30' :
                  (isSpeedProb ? 'bg-sky-500/20 text-sky-300 border-sky-500/30' : 'bg-indigo-500/20 text-indigo-300 border-indigo-500/30'));

                const slotTag = slotStr.split(':')[0] || "Bài tập";

                return `
                  <div class="p-2.5 rounded-lg border ${isProbDone ? 'border-emerald-500/40 bg-emerald-950/25' : 'border-slate-800/90 bg-slate-950/70'} flex items-start justify-between gap-2 transition-all">
                    <div class="flex-1 min-w-0">
                      <div class="flex items-center gap-1.5 flex-wrap mb-1">
                        <span class="text-[9px] font-mono px-1.5 py-0.2 rounded border ${badgeColor} font-semibold">${slotTag}</span>
                        ${p.rating ? `<span class="text-[9px] font-mono px-1.5 py-0.2 rounded bg-slate-800 text-amber-400 font-bold">${p.rating}</span>` : ''}
                        ${p.time_est && p.time_est !== '0m' ? `<span class="text-[9px] font-mono text-slate-400">⏱ ${p.time_est}</span>` : ''}
                      </div>
                      <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="text-xs font-semibold ${isProbDone ? 'text-emerald-400 line-through' : 'text-slate-200 hover:text-indigo-400'} underline line-clamp-1 transition-colors block">
                        🔗 ${p.name}
                      </a>
                      ${p.tag ? `<span class="text-[10px] text-slate-400 mt-0.5 line-clamp-1 block italic">${p.tag}</span>` : ''}
                    </div>
                    <input type="checkbox" onchange="toggleScheduleProblem('${pKey}', '${itemKey}')" ${isProbDone ? 'checked' : ''} class="w-4 h-4 mt-1 rounded border-slate-700 bg-slate-900 text-emerald-500 focus:ring-0 cursor-pointer" title="Đánh dấu đã AC bài này">
                  </div>
                `;
              }).join("")}
            </div>
          </div>

          <!-- Bottom Checkbox Toggle -->
          <div class="pt-2 border-t border-slate-800/60 flex items-center justify-between">
            <span class="text-[11px] ${isDayDone ? 'text-emerald-400 font-semibold' : 'text-slate-400'} font-mono">
              ${isDayDone ? '✅ Đã hoàn thành ngày' : `⏳ Đã giải ${dayDoneCount}/${dayProbs.length} bài`}
            </span>
            <label class="cursor-pointer inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-white">
              <input type="checkbox" onchange="toggleScheduleItem('${itemKey}')" ${isDayDone ? 'checked' : ''} class="w-4 h-4 rounded border-slate-700 bg-slate-800 text-indigo-600 focus:ring-0 cursor-pointer">
              <span>Cả ngày</span>
            </label>
          </div>
        </div>
      `;
    });

    html += `
        </div>
      </div>
    `;
  });

  html += `</div>`;
  el.scheduleContainer.innerHTML = html;
}

window.setScheduleWeek = function(w) {
  state.scheduleFilters.week = w;
  renderSchedule();
};

window.setScheduleType = function(t) {
  state.scheduleFilters.type = t;
  renderSchedule();
};

window.toggleScheduleProblem = function(pKey, dayKey) {
  if (state.completedProblems.has(pKey)) {
    state.completedProblems.delete(pKey);
    state.completedSchedule.delete(dayKey);
  } else {
    state.completedProblems.add(pKey);
    const dayItem = state.data.schedule.find(d => `${d.date}_${d.day_name}` === dayKey);
    if (dayItem && dayItem.problems) {
      const allDone = dayItem.problems.every(p => state.completedProblems.has(p.id));
      if (allDone) state.completedSchedule.add(dayKey);
    }
  }
  localStorage.setItem("cp_completed_problems", JSON.stringify([...state.completedProblems]));
  localStorage.setItem("cp_completed_schedule", JSON.stringify([...state.completedSchedule]));
  updateHeroStats();
  renderSchedule();
};

window.toggleScheduleItem = function(key) {
  const dayItem = state.data.schedule.find(d => `${d.date}_${d.day_name}` === key);
  if (state.completedSchedule.has(key)) {
    state.completedSchedule.delete(key);
    if (dayItem && dayItem.problems) {
      dayItem.problems.forEach(p => state.completedProblems.delete(p.id));
    }
  } else {
    state.completedSchedule.add(key);
    if (dayItem && dayItem.problems) {
      dayItem.problems.forEach(p => state.completedProblems.add(p.id));
    }
  }
  localStorage.setItem("cp_completed_schedule", JSON.stringify([...state.completedSchedule]));
  localStorage.setItem("cp_completed_problems", JSON.stringify([...state.completedProblems]));
  updateHeroStats();
  renderSchedule();
};

// ==========================================
// 🧗 TAB 2: LADDER 16 TRACKER (1700 - 1799)
// ==========================================
function renderLadder16() {
  if (!el.ladder16Container) return;
  const problems = state.data.ladder16 || [];
  if (!problems.length) {
    el.ladder16Container.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải Ladder 16...</div>`;
    return;
  }

  // Filter problems
  let filtered = problems.filter(p => {
    if (state.ladderFilters.status === "REVIEW" && !p.review_needed) return false;
    if (state.ladderFilters.status === "UNSOLVED" && p.solved) return false;
    if (state.ladderFilters.status === "SOLVED" && !p.solved) return false;
    if (state.ladderFilters.diff !== "ALL" && String(p.diff_level) !== String(state.ladderFilters.diff)) return false;
    if (state.ladderFilters.search) {
      const q = state.ladderFilters.search.toLowerCase();
      const matchName = (p.name || "").toLowerCase().includes(q);
      const matchKey = (p.key || "").toLowerCase().includes(q);
      const matchTags = (p.tags || []).join(" ").toLowerCase().includes(q);
      if (!matchName && !matchKey && !matchTags) return false;
    }
    return true;
  });

  const total = problems.length;
  const solvedCount = problems.filter(p => p.solved).length;
  const reviewCount = problems.filter(p => p.review_needed).length;
  const unsolvedCount = total - solvedCount;
  const pct = Math.round((solvedCount / total) * 100);

  let html = `
    <!-- Top Stats & Alert Box -->
    <div class="glass-card rounded-2xl p-5 mb-6 border border-slate-800">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 class="text-lg font-bold text-white flex items-center gap-2">
            🧗 A2OJ Ladder 16 (1700 &le; Rating &le; 1799)
            <span class="text-xs px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono">Handle: DeruckLoveNewTechnology</span>
          </h2>
          <p class="text-xs text-slate-400 mt-1">
            Đã giải <strong>${solvedCount}/${total}</strong> bài (${pct}%). Còn <strong>${unsolvedCount}</strong> bài chưa làm.
          </p>
        </div>
        <div class="text-right">
          <span class="text-xs font-mono text-amber-400 font-bold">⚠️ ${reviewCount} bài giải từ &ge; 2 tháng trước cần Re-solve</span>
        </div>
      </div>

      <!-- Progress Bar -->
      <div class="w-full bg-slate-950 rounded-full h-3 mt-4 border border-slate-800 overflow-hidden">
        <div class="bg-gradient-to-r from-amber-500 to-emerald-500 h-3 rounded-full" style="width: ${pct}%"></div>
      </div>

      <!-- Critical 8-Problem Alert Banner -->
      <div class="mt-4 p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 text-amber-200 text-xs leading-relaxed flex items-start gap-3">
        <span class="text-lg">⚠️</span>
        <div>
          <strong class="font-bold text-amber-300">Lưu ý then chốt từ hệ thống phân tích:</strong>
          Có <strong>${reviewCount} bài quan trọng</strong> trong Ladder 16 bạn đã giải từ rất lâu (2023 - giữa 2024) như 
          <em>Greg and Graph (1700), Password (1700), Lucky Common Subsequence (2000), The Child and Sequence (2300), Tree Requests (2200)</em>.
          Hãy lọc mục <strong>"Cần Ôn Lại"</strong> và giải lại độc lập để phục hồi phản xạ code!
        </div>
      </div>

      <!-- Filters & Search Toolbar -->
      <div class="grid grid-cols-1 sm:grid-cols-12 gap-3 mt-5">
        <div class="sm:col-span-5 relative">
          <input type="text" id="ladder-search-input" value="${state.ladderFilters.search}" placeholder="Tìm theo tên bài, ID (e.g. 295B), tag..." 
                 oninput="setLadderSearch(this.value)"
                 class="w-full pl-9 pr-3 py-2 rounded-xl bg-slate-900 border border-slate-800 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-amber-500">
          <span class="absolute left-3 top-2.5 text-slate-500 text-xs">🔍</span>
        </div>

        <div class="sm:col-span-7 flex items-center gap-2 overflow-x-auto pb-1 scrollbar-none flex-wrap">
          <button onclick="setLadderStatus('ALL')" class="px-3 py-1.5 rounded-lg text-xs font-medium ${state.ladderFilters.status === 'ALL' ? 'bg-amber-600 text-white font-semibold' : 'bg-slate-900 text-slate-400 border border-slate-800'}">Tất cả (${total})</button>
          <button onclick="setLadderStatus('REVIEW')" class="px-3 py-1.5 rounded-lg text-xs font-bold ${state.ladderFilters.status === 'REVIEW' ? 'bg-rose-600 text-white' : 'bg-rose-950/50 text-rose-300 border border-rose-500/30'}">⚠️ Cần Ôn Lại (${reviewCount})</button>
          <button onclick="setLadderStatus('UNSOLVED')" class="px-3 py-1.5 rounded-lg text-xs font-medium ${state.ladderFilters.status === 'UNSOLVED' ? 'bg-slate-700 text-white' : 'bg-slate-900 text-slate-400 border border-slate-800'}">⏳ Chưa làm (${unsolvedCount})</button>
          <button onclick="setLadderStatus('SOLVED')" class="px-3 py-1.5 rounded-lg text-xs font-medium ${state.ladderFilters.status === 'SOLVED' ? 'bg-emerald-600 text-white' : 'bg-slate-900 text-slate-400 border border-slate-800'}">✅ Đã làm (${solvedCount})</button>
        </div>
      </div>
    </div>

    <!-- Problems Grid / Table -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  `;

  filtered.forEach(p => {
    const isDone = p.solved;
    const isReview = p.review_needed;
    const isLocalChecked = state.completedLadder.has(String(p.ladder_idx));

    let cardBorder = isReview ? "border-amber-500/50 bg-amber-950/15" : (isDone ? "border-emerald-500/40 bg-emerald-950/10" : "border-slate-800 bg-slate-900/60");

    html += `
      <div class="rounded-xl border ${cardBorder} p-4 flex flex-col justify-between hover:border-slate-600 transition-all">
        <div>
          <!-- Header ID & Diff -->
          <div class="flex items-center justify-between mb-2">
            <span class="text-xs font-mono font-bold text-slate-400">#${p.ladder_idx} [${p.key || 'CF'}]</span>
            <div class="flex items-center gap-1.5">
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">Mức ${p.diff_level}</span>
              ${p.rating ? `<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-bold">${p.rating}</span>` : ''}
            </div>
          </div>

          <!-- Problem Name & Link -->
          <h4 class="text-sm font-bold text-white mb-1.5 line-clamp-1">
            <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="hover:text-amber-400 transition-colors flex items-center gap-1">
              <span>${p.name}</span>
              <span class="text-xs text-slate-500">↗</span>
            </a>
          </h4>

          <!-- Tags -->
          <div class="flex flex-wrap gap-1 mb-3">
            ${(p.tags || []).slice(0, 3).map(t => `<span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800/80 text-slate-400">${t}</span>`).join('')}
          </div>
        </div>

        <!-- Status & Re-solve Indicator -->
        <div class="pt-3 border-t border-slate-800/80 flex items-center justify-between">
          <div class="flex flex-col">
            ${isReview ? `
              <span class="text-[11px] font-bold text-amber-400 font-mono">⚠️ Cần Ôn Lại</span>
              <span class="text-[10px] text-slate-500">Làm từ: ${p.last_sub ? p.last_sub.split(' ')[0] : 'N/A'}</span>
            ` : (isDone ? `
              <span class="text-[11px] font-semibold text-emerald-400 font-mono">✅ Đã giải</span>
              <span class="text-[10px] text-slate-500">Gần đây</span>
            ` : `
              <span class="text-[11px] font-medium text-slate-500 font-mono">⏳ Chưa làm</span>
            `)}
          </div>

          <label class="cursor-pointer inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-white">
            <input type="checkbox" onchange="toggleLadderItem('${p.ladder_idx}')" ${isLocalChecked ? 'checked' : ''} class="w-4 h-4 rounded border-slate-700 bg-slate-800 text-amber-600 focus:ring-0 cursor-pointer">
            <span class="text-[11px]">Re-solve</span>
          </label>
        </div>
      </div>
    `;
  });

  html += `</div>`;
  el.ladder16Container.innerHTML = html;
}

window.setLadderStatus = function(s) {
  state.ladderFilters.status = s;
  renderLadder16();
};

window.setLadderSearch = function(val) {
  state.ladderFilters.search = val.trim();
  renderLadder16();
};

window.toggleLadderItem = function(idx) {
  if (state.completedLadder.has(idx)) {
    state.completedLadder.delete(idx);
  } else {
    state.completedLadder.add(idx);
  }
  localStorage.setItem("cp_completed_ladder", JSON.stringify([...state.completedLadder]));
  renderLadder16();
};

// ==========================================
// 🧠 TAB 3: 137 BÀI KHÓ ĐÃ QUÊN (HARD REVIEW)
// ==========================================
function renderHardProblems() {
  if (!el.hardContainer) return;
  const problems = state.data.old_hard_problems || [];
  if (!problems.length) {
    el.hardContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải danh sách bài khó...</div>`;
    return;
  }

  // Filter
  let filtered = problems.filter(p => {
    if (state.hardFilters.topic !== "ALL" && p.topic !== state.hardFilters.topic) return false;
    if (state.hardFilters.priority !== "ALL" && !p.priority.includes(state.hardFilters.priority)) return false;
    if (state.hardFilters.days === "180" && p.days_ago < 180) return false;
    if (state.hardFilters.days === "365" && p.days_ago < 365) return false;
    if (state.hardFilters.days === "700" && p.days_ago < 700) return false;
    if (state.hardFilters.search) {
      const q = state.hardFilters.search.toLowerCase();
      const matchName = (p.name || "").toLowerCase().includes(q);
      const matchKey = (p.key || "").toLowerCase().includes(q);
      const matchTags = (p.tags || []).join(" ").toLowerCase().includes(q);
      if (!matchName && !matchKey && !matchTags) return false;
    }
    return true;
  });

  // Sort
  if (state.hardFilters.sortBy === "rating-desc") {
    filtered.sort((a, b) => b.rating - a.rating);
  } else if (state.hardFilters.sortBy === "rating-asc") {
    filtered.sort((a, b) => a.rating - b.rating);
  } else if (state.hardFilters.sortBy === "days-desc") {
    filtered.sort((a, b) => b.days_ago - a.days_ago);
  }

  const total = problems.length;
  const reSolvedCount = state.completedHard.size;
  const pct = Math.round((reSolvedCount / total) * 100);

  // Topics set
  const topics = ["ALL", "Tree", "Graph Theory", "Dynamic Programming", "Data Structures", "Mathematics", "Geometry & Sweepline", "Strings", "Game Theory & Adhoc"];

  let html = `
    <!-- Top Header & Filter Controls -->
    <div class="glass-card rounded-2xl p-5 mb-6 border border-slate-800">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 class="text-lg font-bold text-white flex items-center gap-2">
            🧠 137 Bài Khó Đã Giải &ge; 2 Tháng Trước Cần Phục Hồi Kiến Thức
            <span class="text-xs px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-300 font-mono">Rating 1600 - 2800</span>
          </h2>
          <p class="text-xs text-slate-400 mt-1">
            Các bài tập bạn đã từng giải thành công nhưng chưa từng đụng lại trong hơn 60 ngày. Đây là mỏ vàng để kích hoạt lại tư duy thuật toán trước ngày thi.
          </p>
        </div>
        <div class="text-right">
          <span class="text-xs font-mono text-emerald-400 font-bold">Tiến độ Re-solve: ${reSolvedCount}/${total} bài (${pct}%)</span>
        </div>
      </div>

      <!-- Progress Bar -->
      <div class="w-full bg-slate-950 rounded-full h-3 mt-4 border border-slate-800 overflow-hidden">
        <div class="bg-gradient-to-r from-rose-500 via-amber-500 to-emerald-500 h-3 rounded-full" style="width: ${pct}%"></div>
      </div>

      <!-- Filters Row -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-3 mt-5">
        <!-- Search Input -->
        <div class="lg:col-span-4 relative">
          <input type="text" value="${state.hardFilters.search}" placeholder="Tìm mã bài (e.g. 986E), tên bài, tags..." 
                 oninput="setHardSearch(this.value)"
                 class="w-full pl-9 pr-3 py-2 rounded-xl bg-slate-900 border border-slate-800 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500">
          <span class="absolute left-3 top-2.5 text-slate-500 text-xs">🔍</span>
        </div>

        <!-- Topic Select -->
        <div class="lg:col-span-3">
          <select onchange="setHardTopic(this.value)" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-300 focus:outline-none focus:border-indigo-500">
            ${topics.map(t => `<option value="${t}" ${state.hardFilters.topic === t ? 'selected' : ''}>${t === 'ALL' ? 'Tất cả Chủ đề' : t}</option>`).join('')}
          </select>
        </div>

        <!-- Priority Select -->
        <div class="lg:col-span-3">
          <select onchange="setHardPriority(this.value)" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-300 focus:outline-none focus:border-indigo-500">
            <option value="ALL">Tất cả Mức ưu tiên</option>
            <option value="P1" ${state.hardFilters.priority === 'P1' ? 'selected' : ''}>P1 - Trọng tâm ICPC/OLP (1800-2300)</option>
            <option value="P2" ${state.hardFilters.priority === 'P2' ? 'selected' : ''}>P2 - Master/TST (2400-2800)</option>
            <option value="P3" ${state.hardFilters.priority === 'P3' ? 'selected' : ''}>P3 - Luyện phản xạ (1600-1700)</option>
          </select>
        </div>

        <!-- Sort Select -->
        <div class="lg:col-span-2">
          <select onchange="setHardSort(this.value)" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-300 focus:outline-none focus:border-indigo-500">
            <option value="rating-desc" ${state.hardFilters.sortBy === 'rating-desc' ? 'selected' : ''}>Rating: Cao &rarr; Thấp</option>
            <option value="rating-asc" ${state.hardFilters.sortBy === 'rating-asc' ? 'selected' : ''}>Rating: Thấp &rarr; Cao</option>
            <option value="days-desc" ${state.hardFilters.sortBy === 'days-desc' ? 'selected' : ''}>Ngày chưa làm: Lâu nhất</option>
          </select>
        </div>
      </div>
      
      <div class="text-xs text-slate-400 font-mono mt-3">
        Hiển thị <strong>${filtered.length}</strong> / ${total} bài phù hợp.
      </div>
    </div>

    <!-- Cards Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  `;

  filtered.forEach(p => {
    const isDone = state.completedHard.has(p.key);
    
    // Rating color
    let rColor = "bg-blue-500/20 text-blue-300 border-blue-500/30";
    if (p.rating >= 2400) rColor = "bg-rose-500/25 text-rose-300 border-rose-500/40 font-black";
    else if (p.rating >= 2100) rColor = "bg-amber-500/20 text-amber-300 border-amber-500/40 font-bold";
    else if (p.rating >= 1900) rColor = "bg-purple-500/20 text-purple-300 border-purple-500/30 font-bold";

    html += `
      <div class="rounded-xl border ${isDone ? 'border-emerald-500/40 bg-emerald-950/10' : 'border-slate-800 bg-slate-900/60'} p-4 flex flex-col justify-between hover:border-slate-700 transition-all">
        <div>
          <!-- Header -->
          <div class="flex items-center justify-between mb-2">
            <span class="text-xs font-mono font-bold text-slate-400">CF-${p.key}</span>
            <span class="text-xs font-mono px-2 py-0.5 rounded-full border ${rColor}">
              Rating: ${p.rating}
            </span>
          </div>

          <!-- Title -->
          <h4 class="text-sm font-bold text-white mb-2 line-clamp-1">
            <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="hover:text-indigo-400 transition-colors flex items-center gap-1">
              <span>${p.name}</span>
              <span class="text-xs text-slate-500">↗</span>
            </a>
          </h4>

          <!-- Topic & Priority -->
          <div class="flex items-center gap-1.5 mb-2 flex-wrap">
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-indigo-500/15 text-indigo-300 border border-indigo-500/20">${p.topic}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-400">${p.priority.split(' - ')[0]}</span>
          </div>

          <!-- Tags -->
          <div class="flex flex-wrap gap-1 mb-3">
            ${(p.tags || []).slice(0, 4).map(t => `<span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800/80 text-slate-400">${t}</span>`).join('')}
          </div>
        </div>

        <!-- Days & Checkbox -->
        <div class="pt-3 border-t border-slate-800/80 flex items-center justify-between">
          <div class="flex flex-col">
            <span class="text-[11px] font-mono text-amber-400/90 font-medium">⏳ Chưa đụng: ${p.days_ago} ngày</span>
            <span class="text-[10px] text-slate-500">Lần cuối: ${p.last_sub ? p.last_sub.split(' ')[0] : 'N/A'}</span>
          </div>

          <label class="cursor-pointer inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-white">
            <input type="checkbox" onchange="toggleHardItem('${p.key}')" ${isDone ? 'checked' : ''} class="w-4 h-4 rounded border-slate-700 bg-slate-800 text-emerald-600 focus:ring-0 cursor-pointer">
            <span class="text-[11px] ${isDone ? 'text-emerald-400 font-semibold' : ''}">${isDone ? 'Đã Re-solve' : 'Cần giải'}</span>
          </label>
        </div>
      </div>
    `;
  });

  html += `</div>`;
  el.hardContainer.innerHTML = html;
}

window.setHardSearch = function(val) {
  state.hardFilters.search = val.trim();
  renderHardProblems();
};

window.setHardTopic = function(val) {
  state.hardFilters.topic = val;
  renderHardProblems();
};

window.setHardPriority = function(val) {
  state.hardFilters.priority = val;
  renderHardProblems();
};

window.setHardSort = function(val) {
  state.hardFilters.sortBy = val;
  renderHardProblems();
};

window.toggleHardItem = function(key) {
  if (state.completedHard.has(key)) {
    state.completedHard.delete(key);
  } else {
    state.completedHard.add(key);
  }
  localStorage.setItem("cp_completed_hard", JSON.stringify([...state.completedHard]));
  renderHardProblems();
};

// ==========================================
// ⚡ TAB 4: TRICK LỎ & TEMPLATE NOTE
// ==========================================
function renderTricks() {
  if (!el.tricksContainer) return;
  const tricks = state.data.tricks || [];
  if (!tricks.length) {
    el.tricksContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải trick lỏ...</div>`;
    return;
  }

  let html = `
    <div class="glass-card rounded-2xl p-5 mb-6 border border-slate-800">
      <h2 class="text-lg font-bold text-white flex items-center gap-2">
        ⚡ Tổng Hợp Trick Lỏ, Mẹo Cài Đặt & Chiến Thuật Phòng Thi ICPC
        <span class="text-xs px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono">ICPC & OLP Survival Kit</span>
      </h2>
      <p class="text-xs text-slate-400 mt-1">
        Các mẹo giảm độ phức tạp, bẫy tràn số thường gặp, và cách phối hợp 3 người 1 máy để đạt hiệu suất tối đa.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
  `;

  tricks.forEach((t, idx) => {
    html += `
      <div class="glass-card rounded-xl p-4 border border-slate-800 hover:border-slate-700 transition-all flex flex-col justify-between">
        <div>
          <div class="flex items-center justify-between mb-2">
            <span class="text-xs font-mono px-2 py-0.5 rounded bg-indigo-500/15 text-indigo-300 border border-indigo-500/20 font-bold">${t.category}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded ${t.priority.includes('Bắt buộc') || t.priority.includes('Cực kỳ') ? 'bg-rose-500/20 text-rose-300 font-bold' : 'bg-slate-800 text-slate-400'}">${t.priority}</span>
          </div>

          <h4 class="text-sm font-bold text-white mb-2 leading-snug">${t.trick}</h4>
          
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-slate-800/80 mb-3 text-xs font-mono text-amber-300/90 leading-relaxed">
            <span class="text-slate-500 block text-[10px] uppercase font-bold mb-0.5">⚠️ Bẫy cài đặt / Lưu ý:</span>
            ${t.edge_case}
          </div>
        </div>

        ${t.link ? `
          <div class="pt-2 border-t border-slate-800/60 text-right">
            <a href="${t.link}" target="_blank" rel="noopener noreferrer" class="text-xs font-medium text-indigo-400 hover:text-indigo-300 underline transition-colors">
              Xem bài tập ví dụ ↗
            </a>
          </div>
        ` : ''}
      </div>
    `;
  });

  html += `</div>`;
  el.tricksContainer.innerHTML = html;
}

// ==========================================
// 🗺️ TAB 5: ROADMAP (EXISTING)
// ==========================================
function renderRoadmap() {
  if (!el.roadmapContainer) return;
  const nodes = state.data.roadmap_nodes || [];
  if (!nodes.length) {
    el.roadmapContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải Curriculum Roadmap...</div>`;
    return;
  }

  let html = `
    <div class="glass-card rounded-2xl p-5 mb-6 border border-slate-800">
      <h2 class="text-lg font-bold text-white flex items-center gap-2">
        🗺️ Khung Kiến Thức Chuẩn 4 Cấp Độ (VOI / ICPC Curriculum)
        <span class="text-xs px-2.5 py-0.5 rounded-full bg-violet-500/20 text-violet-300 font-mono">Từ New Roadmap.docx</span>
      </h2>
      <p class="text-xs text-slate-400 mt-1">Phân cấp từ BASIC, INTERMEDIATE đến HARD và INSANE.</p>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
  `;

  ["BASIC", "INTERMEDIATE", "HARD", "INSANE"].forEach(tier => {
    const tierNodes = nodes.filter(n => n.tier === tier);
    html += `
      <div class="glass-card rounded-xl p-4 border border-slate-800">
        <h3 class="text-sm font-bold text-white pb-2 mb-3 border-b border-slate-800 flex items-center justify-between">
          <span>Tier [${tier}]</span>
          <span class="text-xs text-slate-400 font-mono">${tierNodes.length} Topics</span>
        </h3>
        <div class="space-y-2 max-h-[600px] overflow-y-auto pr-1">
          ${tierNodes.map(n => `
            <div class="p-2.5 rounded-lg bg-slate-900 border border-slate-800/80 text-xs">
              <strong class="text-slate-200 block mb-1">${n.title}</strong>
              <span class="text-[10px] text-slate-500 font-mono">${n.category}</span>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  });

  html += `</div>`;
  el.roadmapContainer.innerHTML = html;
}

// ==========================================
// 🎯 TAB 6: EXERCISES LIBRARY (EXISTING)
// ==========================================
function renderExercisesFilters() {
  const exercises = state.data.exercises || [];
  if (!el.platformSelect || !exercises.length) return;

  const platforms = new Set();
  const topics = new Set();

  exercises.forEach(ex => {
    if (ex.platform) platforms.add(ex.platform);
    if (ex.tags) {
      ex.tags.forEach(t => topics.add(t));
    }
  });

  el.platformSelect.innerHTML = `<option value="ALL">Tất cả Nền tảng</option>` + 
    Array.from(platforms).sort().map(p => `<option value="${p}">${p}</option>`).join("");

  if (el.topicChipsContainer) {
    el.topicChipsContainer.innerHTML = `<button class="px-3 py-1 rounded-full text-xs font-mono font-medium transition-all ${state.filters.topic === 'ALL' ? 'bg-indigo-600 text-white' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}" onclick="setExerciseTopic('ALL')">All</button>` +
      Array.from(topics).slice(0, 15).map(t => `
        <button class="px-3 py-1 rounded-full text-xs font-mono font-medium whitespace-nowrap transition-all ${state.filters.topic === t ? 'bg-indigo-600 text-white' : 'bg-slate-900 text-slate-400 hover:text-white border border-slate-800'}" onclick="setExerciseTopic('${t}')">${t}</button>
      `).join("");
  }
}

window.setExerciseTopic = function(t) {
  state.filters.topic = t;
  state.filters.page = 1;
  renderExercisesFilters();
  renderExercises();
};

function renderExercises() {
  if (!el.exercisesContainer) return;
  const exercises = state.data.exercises || [];
  if (!exercises.length) {
    el.exercisesContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono col-span-full">Đang tải danh sách bài tập...</div>`;
    return;
  }

  let filtered = exercises.filter(ex => {
    if (state.filters.platform !== "ALL" && ex.platform !== state.filters.platform) return false;
    if (state.filters.difficulty !== "ALL" && ex.difficulty !== state.filters.difficulty) return false;
    if (state.filters.topic !== "ALL" && !(ex.tags || []).includes(state.filters.topic)) return false;
    if (state.filters.search) {
      const q = state.filters.search.toLowerCase();
      const matchTitle = (ex.title || "").toLowerCase().includes(q);
      const matchId = (ex.id || "").toLowerCase().includes(q);
      const matchNotes = (ex.notes || "").toLowerCase().includes(q);
      if (!matchTitle && !matchId && !matchNotes) return false;
    }
    return true;
  });

  if (state.filters.sortBy === "rating-desc") {
    filtered.sort((a, b) => (b.rating || 0) - (a.rating || 0) || String(a.title || "").localeCompare(String(b.title || "")));
  } else if (state.filters.sortBy === "rating-asc") {
    filtered.sort((a, b) => (a.rating || 0) - (b.rating || 0) || String(a.title || "").localeCompare(String(b.title || "")));
  } else if (state.filters.sortBy === "title") {
    filtered.sort((a, b) => String(a.title || "").localeCompare(String(b.title || "")));
  }

  const totalPages = Math.max(1, Math.ceil(filtered.length / state.filters.pageSize));
  if (state.filters.page > totalPages) state.filters.page = totalPages;

  if (el.problemCountText) {
    el.problemCountText.textContent = `Hiển thị ${filtered.length} / ${exercises.length} bài tập (Trang ${state.filters.page}/${totalPages}).`;
  }

  const start = (state.filters.page - 1) * state.filters.pageSize;
  const pageItems = filtered.slice(start, start + state.filters.pageSize);

  el.exercisesContainer.innerHTML = pageItems.map((p, idx) => {
    const key = p.id || p.url;
    const isSolved = p.solved || state.solvedProblems.has(key);
    const rank = getCfRank(p.rating || 1500);
    return `
    <div class="glass-card rounded-xl p-4 border ${isSolved ? 'border-emerald-500/40 bg-emerald-950/10' : 'border-slate-800'} hover:border-slate-700 transition-all flex flex-col justify-between">
      <div>
        <div class="flex items-center justify-between mb-2">
          <span class="text-xs font-mono font-bold text-slate-400">#${start + idx + 1} &bull; ${p.id || 'EX'}</span>
          <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">${p.platform || 'CP'}</span>
        </div>
        <h4 class="text-sm font-bold text-white mb-2 line-clamp-2">
          <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="hover:text-indigo-400 transition-colors">${p.title || p.url}</a>
        </h4>
        <div class="flex flex-wrap gap-1 mb-3">
          ${(p.tags || []).slice(0, 3).map(t => `<span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800/80 text-slate-400">${t}</span>`).join('')}
        </div>
      </div>
      <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-xs">
        <span class="font-mono font-bold px-2 py-0.5 rounded" style="color:${rank.color}; background:${rank.bg}; border:1px solid ${rank.border}">
          ${p.rating ? `Rating ${p.rating}` : (p.difficulty || 'Normal')}
        </span>
        <button onclick="toggleExerciseSolved('${String(key).replace(/'/g, "\\'")}')" class="px-2.5 py-1 rounded-lg font-semibold transition-colors cursor-pointer ${isSolved ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40' : 'bg-slate-800 hover:bg-slate-700 text-slate-300'}">
          ${isSolved ? '✅ Đã AC' : '⬜ Đánh dấu AC'}
        </button>
      </div>
    </div>
  `;
  }).join('');

  if (el.paginationContainer) {
    if (totalPages <= 1) {
      el.paginationContainer.innerHTML = "";
    } else {
      el.paginationContainer.innerHTML = `
        <div class="flex items-center justify-center gap-2 flex-wrap">
          <button onclick="setExercisePage(${state.filters.page - 1})" ${state.filters.page <= 1 ? 'disabled' : ''} class="px-3 py-1.5 rounded-lg text-xs font-mono bg-slate-900 border border-slate-800 text-slate-300 disabled:opacity-40 hover:bg-slate-800 cursor-pointer">← Trước</button>
          <span class="text-xs font-mono text-slate-400 px-3">Trang ${state.filters.page} / ${totalPages}</span>
          <button onclick="setExercisePage(${state.filters.page + 1})" ${state.filters.page >= totalPages ? 'disabled' : ''} class="px-3 py-1.5 rounded-lg text-xs font-mono bg-slate-900 border border-slate-800 text-slate-300 disabled:opacity-40 hover:bg-slate-800 cursor-pointer">Sau →</button>
        </div>
      `;
    }
  }
}

window.setExercisePage = function(page) {
  state.filters.page = Math.max(1, page);
  renderExercises();
  window.scrollTo({ top: 0, behavior: 'smooth' });
};

window.toggleExerciseSolved = function(key) {
  if (state.solvedProblems.has(key)) {
    state.solvedProblems.delete(key);
  } else {
    state.solvedProblems.add(key);
  }
  localStorage.setItem("cp_solved_problems", JSON.stringify([...state.solvedProblems]));
  renderExercises();
};

// ==========================================
// 🎮 TAB 0: DAILY CONTEST & LEO RANK (ELO 800+)
// ==========================================
const ELO_STORAGE_KEY = "cp_elo_profile_v1";

const CF_RANKS = [
  { min: 3000, name: "Legendary Grandmaster", short: "LGM", color: "#ef4444", bg: "rgba(239,68,68,0.18)", border: "rgba(239,68,68,0.5)" },
  { min: 2600, name: "International Grandmaster", short: "IGM", color: "#ef4444", bg: "rgba(239,68,68,0.15)", border: "rgba(239,68,68,0.4)" },
  { min: 2400, name: "Grandmaster", short: "GM", color: "#f87171", bg: "rgba(248,113,113,0.15)", border: "rgba(248,113,113,0.4)" },
  { min: 2300, name: "International Master", short: "IM", color: "#fb923c", bg: "rgba(251,146,60,0.15)", border: "rgba(251,146,60,0.4)" },
  { min: 2100, name: "Master", short: "M", color: "#fbbf24", bg: "rgba(251,191,36,0.15)", border: "rgba(251,191,36,0.4)" },
  { min: 1900, name: "Candidate Master", short: "CM", color: "#c084fc", bg: "rgba(192,132,252,0.15)", border: "rgba(192,132,252,0.4)" },
  { min: 1600, name: "Expert", short: "EX", color: "#60a5fa", bg: "rgba(96,165,250,0.15)", border: "rgba(96,165,250,0.4)" },
  { min: 1400, name: "Specialist", short: "SP", color: "#22d3ee", bg: "rgba(34,211,238,0.15)", border: "rgba(34,211,238,0.4)" },
  { min: 1200, name: "Pupil", short: "PU", color: "#4ade80", bg: "rgba(74,222,128,0.15)", border: "rgba(74,222,128,0.4)" },
  { min: 0,    name: "Newbie", short: "NB", color: "#94a3b8", bg: "rgba(148,163,184,0.15)", border: "rgba(148,163,184,0.35)" }
];

function getCfRank(rating) {
  const r = Number(rating) || 800;
  for (const tier of CF_RANKS) {
    if (r >= tier.min) return tier;
  }
  return CF_RANKS[CF_RANKS.length - 1];
}

function getNextCfRank(rating) {
  const r = Number(rating) || 800;
  const asc = [...CF_RANKS].reverse();
  for (const tier of asc) {
    if (tier.min > r) return tier;
  }
  return null;
}

function getTodayDateStr() {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, "0");
  const d = String(now.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function loadEloProfile() {
  const raw = localStorage.getItem(ELO_STORAGE_KEY);
  if (raw) {
    try {
      const parsed = JSON.parse(raw);
      return {
        elo: typeof parsed.elo === "number" ? parsed.elo : 800,
        peakElo: typeof parsed.peakElo === "number" ? parsed.peakElo : 800,
        streak: parsed.streak || 0,
        lastContestDate: parsed.lastContestDate || null,
        history: Array.isArray(parsed.history) ? parsed.history : [],
        learnedKnowledge: Array.isArray(parsed.learnedKnowledge) ? parsed.learnedKnowledge : [],
        displayName: parsed.displayName || "Deruck Phung",
        cfHandle: parsed.cfHandle || "DeruckLoveNewTechnology",
        targetRank: parsed.targetRank || 1900,
        xp: typeof parsed.xp === "number" ? parsed.xp : 0,
        claimedQuests: parsed.claimedQuests || {},
        blindMode: Boolean(parsed.blindMode),
        revealedHints: parsed.revealedHints || {},
        cfLiveStats: parsed.cfLiveStats || null,
        currentContest: parsed.currentContest || null,
        settings: Object.assign({ count: 5, mode: "elo-scaled", onlyCodeforces: true }, parsed.settings || {})
      };
    } catch (e) {
      console.warn("Invalid ELO profile in storage, resetting:", e);
    }
  }
  return {
    elo: 800,
    peakElo: 800,
    streak: 0,
    lastContestDate: null,
    history: [],
    learnedKnowledge: [],
    displayName: "Deruck Phung",
    cfHandle: "DeruckLoveNewTechnology",
    targetRank: 1900,
    xp: 0,
    claimedQuests: {},
    blindMode: false,
    revealedHints: {},
    cfLiveStats: null,
    currentContest: null,
    settings: { count: 5, mode: "elo-scaled", onlyCodeforces: true }
  };
}

function saveEloProfile(profile) {
  localStorage.setItem(ELO_STORAGE_KEY, JSON.stringify(profile));
}

function seededRng(seedStr) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < seedStr.length; i++) {
    h ^= seedStr.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return function() {
    h += 0x6D2B79F5;
    let t = Math.imul(h ^ (h >>> 15), 1 | h);
    t ^= t + Math.imul(t ^ (t >>> 7), 61 | t);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function getEligiblePool(onlyCodeforces) {
  const nonProb = ["discuss.codechef", "youtube.com", "drive.google", "docs.google", "github.com", "notion.so", "wikipedia.org", "cp-algorithms.com", "vnoi.info/wiki", "usaco.guide"];
  return (state.data.exercises || []).filter(ex => {
    if (!ex.url) return false;
    const u = ex.url.toLowerCase();
    if (nonProb.some(bad => u.includes(bad))) return false;
    if (onlyCodeforces && ex.platform !== "Codeforces") return false;
    return (ex.rating || 0) >= 800;
  });
}

function buildTargetRatings(elo, count, mode) {
  const targets = [];
  if (mode === "boss-hard") {
    const minR = 1900;
    const maxR = 2700;
    for (let i = 0; i < count; i++) {
      const r = count === 1 ? minR : minR + ((maxR - minR) * i) / (count - 1);
      targets.push(Math.round(r / 100) * 100);
    }
    return targets;
  }
  if (mode === "open-ladder") {
    const minR = 800;
    const maxR = 2600;
    for (let i = 0; i < count; i++) {
      const r = count === 1 ? minR : minR + ((maxR - minR) * i) / (count - 1);
      targets.push(Math.round(r / 100) * 100);
    }
    return targets;
  }
  // elo-scaled: gentle warm-up + steady climb + 1-2 hard stretch slots at the end
  const base = Math.max(800, Math.round(elo / 100) * 100);
  const startR = Math.max(800, base - 100);
  const maxHard = Math.min(3200, base + 800);
  for (let i = 0; i < count; i++) {
    const t = count === 1 ? 0 : i / (count - 1);
    // Curve slightly upward for the last 1-2 hard slots
    const r = startR + (maxHard - startR) * Math.pow(t, 1.15);
    targets.push(Math.min(3300, Math.round(r / 100) * 100));
  }
  return targets;
}

function generateDailyContest(profile, seedOffset = 0) {
  const today = getTodayDateStr();
  const { count, mode, onlyCodeforces } = profile.settings;
  const pool = getEligiblePool(onlyCodeforces);
  const rng = seededRng(`${today}|offset=${seedOffset}|mode=${mode}|cf=${onlyCodeforces}|n=${count}`);
  const targets = buildTargetRatings(profile.elo, count, mode);

  const usedUrls = new Set();
  const picked = [];

  for (const target of targets) {
    let candidates = [];
    // Prefer unsolved problems within ±100 of target first; if none, use full rated pool within ±100, then widen
    for (let tol = 0; tol <= 200; tol += 100) {
      candidates = pool.filter(p => !usedUrls.has(p.url) && !p.solved && !state.solvedProblems.has(p.id || p.url) && Math.abs((p.rating || 1500) - target) <= tol);
      if (candidates.length > 0) break;
    }
    if (!candidates.length) {
      for (let tol = 0; tol <= 1500; tol += 100) {
        candidates = pool.filter(p => !usedUrls.has(p.url) && Math.abs((p.rating || 1500) - target) <= tol);
        if (candidates.length > 0) break;
      }
    }
    if (!candidates.length) {
      candidates = pool.filter(p => !usedUrls.has(p.url));
    }
    if (!candidates.length) break;
    const choice = candidates[Math.floor(rng() * candidates.length)];
    usedUrls.add(choice.url);
    picked.push({
      id: choice.id || choice.url,
      title: choice.title || choice.url,
      url: choice.url,
      platform: choice.platform || "CP",
      rating: choice.rating || 1500,
      tags: choice.tags || [],
      status: "pending" // 'pending' | 'ac' | 'wa'
    });
  }

  // Sort strictly Easy -> Hard (khó dần giống contest!)
  picked.sort((a, b) => (a.rating || 0) - (b.rating || 0));

  // Inject 1-2 new knowledge topics onto the hardest 1-2 problems of the day
  const allTopics = state.data.knowledge_topics || [];
  const learnedSet = new Set(profile.learnedKnowledge || []);
  let candidateTopics = allTopics.filter(t => !learnedSet.has(t.topic_id));
  if (candidateTopics.length < 2) candidateTopics = [...allTopics];
  // Prefer intermediate/advanced topics (chapter >= 07) for hard contest problems
  const advTopics = candidateTopics.filter(t => {
    const ch = parseInt(String(t.topic_id || "0").split(".")[0], 10);
    return !isNaN(ch) && ch >= 7;
  });
  const topicPool = advTopics.length >= 2 ? advTopics : candidateTopics;

  const numKnowledgeSlots = picked.length >= 5 ? 2 : 1;
  const chosenTopics = [];
  const usedTopicIds = new Set();
  for (let k = 0; k < numKnowledgeSlots && topicPool.length > 0; k++) {
    const avail = topicPool.filter(t => !usedTopicIds.has(t.topic_id));
    if (!avail.length) break;
    const tChoice = avail[Math.floor(rng() * avail.length)];
    usedTopicIds.add(tChoice.topic_id);
    chosenTopics.push(tChoice);
  }

  // Attach chosen topics to the hardest 1-2 problems (end of sorted array)
  for (let k = 0; k < chosenTopics.length; k++) {
    const probIdx = picked.length - 1 - k;
    if (probIdx < 0) break;
    const topicObj = chosenTopics[k];
    const topicProbs = (topicObj.problems || []).filter(tp => tp.url);
    const hardTopicProb = topicProbs.find(tp => (tp.rating || 0) >= 1700) || topicProbs[0] || null;
    picked[probIdx].knowledgeSpot = {
      topic_id: topicObj.topic_id,
      topic: topicObj.topic,
      focus: hardTopicProb ? hardTopicProb.focus : "Nắm vững kỹ thuật cốt lõi và nhận diện dấu hiệu áp dụng trong bài khó.",
      sampleId: hardTopicProb ? hardTopicProb.id : null,
      sampleTitle: hardTopicProb ? hardTopicProb.title : null,
      sampleUrl: hardTopicProb ? hardTopicProb.url : null,
      sampleRating: hardTopicProb ? hardTopicProb.rating : null,
      samplePlatform: hardTopicProb ? hardTopicProb.platform : null
    };
  }

  return {
    date: today,
    seedOffset,
    count: picked.length,
    mode,
    startedAt: Date.now(),
    submitted: false,
    problems: picked
  };
}

function expectedScore(elo, problemRating) {
  return 1 / (1 + Math.pow(10, (problemRating - elo) / 400));
}

function computeContestEloOutcome(currentElo, problems, historyCount) {
  if (!problems || !problems.length) {
    return { delta: 0, newElo: currentElo, performance: currentElo, solvedCount: 0 };
  }
  let actual = 0;
  let expected = 0;
  let solvedCount = 0;
  for (const p of problems) {
    const s = p.status === "ac" ? 1 : 0;
    actual += s;
    if (s === 1) solvedCount++;
    expected += expectedScore(currentElo, p.rating || 1500);
  }
  const K = historyCount < 5 ? 80 : 56;
  let delta = Math.round(K * (actual - expected));
  // Bonus +15 if swept all problems in contest!
  if (solvedCount === problems.length && problems.length >= 4) {
    delta += 15;
  }
  const newElo = Math.max(400, currentElo + delta);

  // Performance rating via binary search
  let perf = currentElo;
  const ratings = problems.map(p => p.rating || 1500);
  if (solvedCount === 0) {
    perf = Math.max(400, Math.min(...ratings) - 250);
  } else if (solvedCount === problems.length) {
    perf = Math.max(...ratings) + 250;
  } else {
    let lo = 400, hi = 3600;
    for (let it = 0; it < 30; it++) {
      const mid = (lo + hi) / 2;
      const sumE = ratings.reduce((acc, r) => acc + expectedScore(mid, r), 0);
      if (sumE < actual) lo = mid;
      else hi = mid;
    }
    perf = Math.round((lo + hi) / 2);
  }

  return { delta: newElo - currentElo, newElo, performance: perf, solvedCount };
}

let dailyTimerInterval = null;

function formatDuration(sec) {
  const s = Math.max(0, Math.floor(sec));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const rem = s % 60;
  return [h, m, rem].map(v => String(v).padStart(2, "0")).join(":");
}

function buildEloChartSvg(profile) {
  const points = [{ idx: 0, elo: 800, label: "Start" }];
  profile.history.forEach((h, i) => {
    points.push({ idx: i + 1, elo: h.eloAfter, label: h.date });
  });

  const W = 540, H = 170, padX = 36, padY = 20;
  const elos = points.map(p => p.elo);
  const minE = Math.min(700, ...elos) - 80;
  const maxE = Math.max(1300, ...elos) + 80;
  const spanE = Math.max(200, maxE - minE);

  const coords = points.map((p, i) => {
    const x = points.length === 1 ? W / 2 : padX + (i / (points.length - 1)) * (W - 2 * padX);
    const y = H - padY - ((p.elo - minE) / spanE) * (H - 2 * padY);
    return { x, y, ...p };
  });

  const polyPoints = coords.map(c => `${c.x.toFixed(1)},${c.y.toFixed(1)}`).join(" ");
  const bands = [
    { r: 1200, c: "#4ade80", name: "Pupil 1200" },
    { r: 1400, c: "#22d3ee", name: "Spec 1400" },
    { r: 1600, c: "#60a5fa", name: "Expert 1600" },
    { r: 1900, c: "#c084fc", name: "CM 1900" },
    { r: 2100, c: "#fbbf24", name: "Master 2100" },
    { r: 2400, c: "#f87171", name: "GM 2400" }
  ].filter(b => b.r >= minE && b.r <= maxE);

  return `
    <svg viewBox="0 0 ${W} ${H}" class="w-full h-44 overflow-visible">
      ${bands.map(b => {
        const y = H - padY - ((b.r - minE) / spanE) * (H - 2 * padY);
        return `
          <line x1="${padX}" y1="${y.toFixed(1)}" x2="${W - padX}" y2="${y.toFixed(1)}" stroke="${b.c}" stroke-opacity="0.25" stroke-dasharray="4 4" />
          <text x="${padX - 4}" y="${(y + 3).toFixed(1)}" text-anchor="end" fill="${b.c}" font-size="9" font-family="monospace">${b.r}</text>
        `;
      }).join("")}
      ${coords.length > 1 ? `<polyline fill="none" stroke="#818cf8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" points="${polyPoints}" />` : ""}
      ${coords.map(c => {
        const tier = getCfRank(c.elo);
        return `
          <circle cx="${c.x.toFixed(1)}" cy="${c.y.toFixed(1)}" r="4.5" fill="${tier.color}" stroke="#0b0f19" stroke-width="1.5">
            <title>${c.label}: ${c.elo} (${tier.name})</title>
          </circle>
        `;
      }).join("")}
    </svg>
  `;
}

function renderDailyContest() {
  if (!el.dailyContainer) return;
  if (!(state.data.exercises || []).length) {
    el.dailyContainer.innerHTML = `<div class="text-center py-12 text-slate-500 font-mono">Đang tải dữ liệu bài tập...</div>`;
    return;
  }

  const profile = loadEloProfile();
  const today = getTodayDateStr();
  const hasKnowledgeSpot = profile.currentContest && (profile.currentContest.problems || []).some(p => p.knowledgeSpot);
  if (!profile.currentContest || profile.currentContest.date !== today || (!hasKnowledgeSpot && (state.data.knowledge_topics || []).length > 0)) {
    const nextOffset = profile.currentContest && profile.currentContest.date === today ? profile.currentContest.seedOffset : 0;
    profile.currentContest = generateDailyContest(profile, nextOffset);
    saveEloProfile(profile);
  }

  const contest = profile.currentContest;
  const rank = getCfRank(profile.elo);
  const nextRank = getNextCfRank(profile.elo);
  const prevTierMin = rank.min;
  const nextTierMin = nextRank ? nextRank.min : 3200;
  const progressPct = nextRank ? Math.min(100, Math.max(0, Math.round(((profile.elo - prevTierMin) / (nextTierMin - prevTierMin)) * 100))) : 100;

  const preview = computeContestEloOutcome(profile.elo, contest.problems, profile.history.length);
  const deltaSign = preview.delta >= 0 ? "+" : "";
  const deltaColor = preview.delta > 0 ? "text-emerald-400" : (preview.delta < 0 ? "text-rose-400" : "text-slate-400");

  // Personal Leaderboard sorted by Performance desc, then solvedCount desc
  const leaderboard = [...profile.history].sort((a, b) => (b.performance - a.performance) || (b.solvedCount - a.solvedCount) || (b.delta - a.delta));
  const bestPerf = leaderboard.length ? leaderboard[0].performance : profile.elo;

  el.dailyContainer.innerHTML = `
    <!-- Top Gamified Elo & Rank Banner -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 mb-6">
      <!-- Elo Profile Card -->
      <div class="glass-card rounded-2xl p-5 border border-slate-800 lg:col-span-2">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-4">
          <div class="flex items-center gap-4">
            <div class="w-14 h-14 rounded-2xl flex items-center justify-center font-black font-mono text-xl border shadow-lg" style="color:${rank.color}; background:${rank.bg}; border-color:${rank.border}">
              ${rank.short}
            </div>
            <div>
              <div class="text-xs font-mono text-slate-400">RANK CODEFORCES CÁ NHÂN</div>
              <div class="text-2xl font-black tracking-tight flex items-center gap-2" style="color:${rank.color}">
                ${rank.name}
                <span class="text-white font-mono text-xl">(${profile.elo})</span>
              </div>
              <div class="text-xs text-slate-400 mt-0.5">
                Khởi đầu: <span class="font-mono text-slate-300">800</span> &bull;
                Đỉnh cao (Peak): <span class="font-mono text-amber-400 font-bold">${profile.peakElo}</span> &bull;
                Chuỗi ngày: <span class="font-mono text-emerald-400 font-bold">🔥 ${profile.streak}</span>
              </div>
            </div>
          </div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="px-3 py-1.5 rounded-xl text-xs font-mono font-bold bg-amber-500/15 text-amber-300 border border-amber-500/30">⭐ ${profile.xp || 0} XP</span>
            <button onclick="openProfileModal()" class="game-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-indigo-600/25 hover:bg-indigo-600/40 text-indigo-200 border border-indigo-500/40 cursor-pointer">⚙️ Cập nhật & Sync CF</button>
            <button onclick="exportEloProfile()" class="game-btn px-3 py-1.5 rounded-xl text-xs font-semibold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-700 cursor-pointer">💾 Sao lưu</button>
            <button onclick="resetEloProfile()" class="game-btn px-3 py-1.5 rounded-xl text-xs font-semibold bg-rose-950/60 hover:bg-rose-900/70 text-rose-300 border border-rose-800/60 cursor-pointer">↺ Reset 800</button>
          </div>
        </div>

        <!-- Progress bar to next rank -->
        <div class="mb-4">
          <div class="flex justify-between text-xs font-mono mb-1.5">
            <span class="text-slate-400">Tiến trình lên hạng tiếp theo</span>
            <span style="color:${nextRank ? nextRank.color : '#ef4444'}">
              ${nextRank ? `${nextRank.name} (${nextRank.min}) — còn ${nextRank.min - profile.elo} Elo` : '🏆 Đã chạm đỉnh Legendary Grandmaster!'}
            </span>
          </div>
          <div class="w-full h-2.5 rounded-full bg-slate-900 border border-slate-800 overflow-hidden">
            <div class="h-full rounded-full transition-all duration-500" style="width:${progressPct}%; background:${rank.color}"></div>
          </div>
        </div>

        <!-- Elo Chart -->
        <div class="bg-slate-950/60 rounded-xl p-3 border border-slate-800/80">
          <div class="flex items-center justify-between text-xs font-mono text-slate-400 mb-1">
            <span>📈 Biểu đồ leo Rank (${profile.history.length} contest đã nộp)</span>
            <span>Performance kỷ lục: <strong class="text-amber-400">${bestPerf}</strong></span>
          </div>
          ${buildEloChartSvg(profile)}
        </div>
      </div>

      <!-- Rank Ladder Tiers Card -->
      <div class="glass-card rounded-2xl p-5 border border-slate-800 flex flex-col justify-between">
        <div>
          <h3 class="text-sm font-bold text-white mb-3 flex items-center justify-between">
            <span>🏅 Thang Rank Codeforces</span>
            <span class="text-[11px] font-mono text-slate-400">Scale 800 → 3000+</span>
          </h3>
          <div class="space-y-1.5 max-h-64 overflow-y-auto pr-1">
            ${CF_RANKS.map(tier => {
              const isCurrent = tier.name === rank.name;
              const unlocked = profile.peakElo >= tier.min;
              return `
                <div class="flex items-center justify-between px-2.5 py-1.5 rounded-lg text-xs font-mono border ${isCurrent ? 'bg-slate-800/90 border-indigo-500/60 shadow' : 'bg-slate-950/40 border-slate-800/60'}">
                  <span class="flex items-center gap-2 font-semibold" style="color:${tier.color}">
                    <span>${isCurrent ? '👉' : (unlocked ? '✅' : '🔒')}</span>
                    <span>${tier.name}</span>
                  </span>
                  <span class="text-slate-400">${tier.min}+</span>
                </div>
              `;
            }).join("")}
          </div>
        </div>
      </div>
    </div>

    <!-- Gamified Quests & Arcade Mode Selector -->
    ${(() => {
      const acCount = contest.problems.filter(p => p.status === "ac").length;
      const hardKnowledgeDone = contest.problems.some(p => p.knowledgeSpot && (p.status === "ac" || (profile.learnedKnowledge || []).includes(p.knowledgeSpot.topic_id)));
      const quests = [
        { id: `q1-${today}`, title: "First Blood Hôm Nay", desc: "AC ít nhất 1 bài trong Contest", reward: 15, eloBonus: 5, done: acCount >= 1 },
        { id: `q2-${today}`, title: "Thợ Săn Kiến Thức", desc: "AC hoặc học 1 bài 🧠 Kiến thức mới", reward: 25, eloBonus: 10, done: hardKnowledgeDone },
        { id: `q3-${today}`, title: "Chiến Binh Bền Bỉ", desc: "Hoàn tất nộp Contest hôm nay", reward: 20, eloBonus: 8, done: Boolean(contest.submitted) }
      ];
      const badges = [
        { icon: "🩸", name: "First Blood", ok: profile.history.length >= 1 },
        { icon: "🔥", name: "Streak 3+", ok: profile.streak >= 3 },
        { icon: "💚", name: "Pupil 1200", ok: profile.peakElo >= 1200 },
        { icon: "🩵", name: "Spec 1400", ok: profile.peakElo >= 1400 },
        { icon: "💙", name: "Expert 1600", ok: profile.peakElo >= 1600 },
        { icon: "🧠", name: "Học 5+ Chủ đề", ok: (profile.learnedKnowledge || []).length >= 5 }
      ];
      return `
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 mb-6">
          <div class="glass-card rounded-2xl p-5 border border-slate-800 lg:col-span-2">
            <div class="flex items-center justify-between mb-3">
              <h3 class="text-sm font-extrabold text-white flex items-center gap-2">🎯 Nhiệm Vụ Thử Thách Hôm Nay (Nhận +XP & +Elo Bonus)</h3>
              <span class="text-[11px] font-mono text-slate-400">Handle: <strong class="text-amber-300">${profile.cfHandle}</strong></span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
              ${quests.map(q => {
                const claimed = Boolean((profile.claimedQuests || {})[q.id]);
                return `
                  <div class="p-3.5 rounded-xl bg-slate-950/70 border ${claimed ? 'border-emerald-500/40' : (q.done ? 'border-emerald-400 quest-ready' : 'border-slate-800')} flex flex-col justify-between gap-2.5">
                    <div>
                      <div class="text-xs font-bold text-white flex items-center justify-between">
                        <span>${q.title}</span>
                        <span class="text-[10px] font-mono text-amber-300">+${q.reward}XP / +${q.eloBonus}Elo</span>
                      </div>
                      <p class="text-[11px] text-slate-400 mt-1">${q.desc}</p>
                    </div>
                    <button onclick="claimDailyQuest('${q.id}', ${q.reward}, ${q.eloBonus})" ${!q.done || claimed ? 'disabled' : ''} class="game-btn w-full py-1.5 rounded-lg text-xs font-bold cursor-pointer ${claimed ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40' : (q.done ? 'bg-gradient-to-r from-emerald-500 to-teal-500 text-white shadow' : 'bg-slate-900 text-slate-500 border border-slate-800 opacity-60')}">
                      ${claimed ? '✅ Đã nhận thưởng' : (q.done ? '🎁 Nhận Thưởng Ngay' : '⏳ Chưa đạt')}
                    </button>
                  </div>
                `;
              }).join("")}
            </div>
          </div>
          <div class="glass-card rounded-2xl p-5 border border-slate-800">
            <h3 class="text-sm font-extrabold text-white mb-3">🏆 Huy Hiệu Thành Tựu</h3>
            <div class="grid grid-cols-3 gap-2">
              ${badges.map(b => `
                <div class="p-2 rounded-xl text-center border ${b.ok ? 'bg-indigo-950/50 border-indigo-500/50 text-white' : 'bg-slate-950/50 border-slate-800/70 text-slate-500 opacity-60'}">
                  <div class="text-lg">${b.icon}</div>
                  <div class="text-[10px] font-mono font-semibold mt-0.5 truncate">${b.name}</div>
                </div>
              `).join("")}
            </div>
          </div>
        </div>
      `;
    })()}

    <!-- Daily Contest Arena -->
    <div class="glass-card rounded-2xl p-5 sm:p-6 border border-slate-800 mb-6">
      <!-- Quick Arcade Mode Buttons Row -->
      <div class="flex flex-wrap items-center gap-2 pb-4 mb-4 border-b border-slate-800/80">
        <span class="text-xs font-mono text-slate-400 mr-1">🕹️ Chế độ chơi:</span>
        <button onclick="selectArcadeMode(3, 'elo-scaled')" class="game-btn px-3 py-1.5 rounded-xl text-xs font-bold border cursor-pointer ${profile.settings.count === 3 && profile.settings.mode === 'elo-scaled' ? 'bg-cyan-500/25 border-cyan-400 text-cyan-200' : 'bg-slate-900 border-slate-700 text-slate-300'}">⚡ Speedrun (3 bài)</button>
        <button onclick="selectArcadeMode(5, 'elo-scaled')" class="game-btn px-3 py-1.5 rounded-xl text-xs font-bold border cursor-pointer ${profile.settings.count === 5 && profile.settings.mode === 'elo-scaled' ? 'bg-indigo-500/25 border-indigo-400 text-indigo-200' : 'bg-slate-900 border-slate-700 text-slate-300'}">🎯 Standard Div.2 (5 bài)</button>
        <button onclick="selectArcadeMode(8, 'open-ladder')" class="game-btn px-3 py-1.5 rounded-xl text-xs font-bold border cursor-pointer ${profile.settings.count === 8 ? 'bg-amber-500/25 border-amber-400 text-amber-200' : 'bg-slate-900 border-slate-700 text-slate-300'}">🔥 Marathon (8 bài)</button>
        <button onclick="selectArcadeMode(4, 'boss-hard')" class="game-btn px-3 py-1.5 rounded-xl text-xs font-bold border cursor-pointer ${profile.settings.mode === 'boss-hard' ? 'bg-rose-500/25 border-rose-400 text-rose-200' : 'bg-slate-900 border-slate-700 text-slate-300'}">🧠 Boss Kiến Thức (1900+)</button>
        <button onclick="toggleBlindMode()" class="game-btn ml-auto px-3 py-1.5 rounded-xl text-xs font-bold border cursor-pointer ${profile.blindMode ? 'bg-purple-600/30 border-purple-400 text-purple-200' : 'bg-slate-900 border-slate-700 text-slate-300'}">
          ${profile.blindMode ? '🙈 Blind Mode: BẬT (Giấu Tag/Rating)' : '👁️ Blind Mode: TẮT'}
        </button>
      </div>
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 pb-5 border-b border-slate-800">
        <div>
          <div class="flex items-center gap-2 flex-wrap mb-1">
            <span class="px-2.5 py-0.5 rounded-full text-xs font-mono bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 font-bold">
              📅 Daily Contest • ${contest.date} (Lần #${contest.seedOffset + 1})
            </span>
            <span id="daily-contest-timer" class="px-2.5 py-0.5 rounded-full text-xs font-mono bg-slate-900 text-amber-300 border border-slate-700">
              ⏱️ ${formatDuration((Date.now() - contest.startedAt) / 1000)}
            </span>
            ${contest.submitted ? '<span class="px-2.5 py-0.5 rounded-full text-xs font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">✅ Đã nộp & tính Elo</span>' : ''}
          </div>
          <h2 class="text-xl font-extrabold text-white">Đề Thi Random Hôm Nay (Sắp Xếp Khó Dần A → ${String.fromCharCode(64 + contest.problems.length)})</h2>
          <p class="text-xs text-slate-400 mt-1">
            Dự kiến nếu nộp ngay: <span class="font-mono font-bold text-white">${preview.solvedCount}/${contest.problems.length} AC</span> &bull;
            Performance: <span class="font-mono font-bold text-amber-400">${preview.performance}</span> &bull;
            Biến động Elo: <span class="font-mono font-bold ${deltaColor}">${deltaSign}${preview.delta}</span>
          </p>
        </div>

        <!-- Contest Controls -->
        <div class="flex flex-wrap items-center gap-2">
          <select onchange="updateDailySetting('count', Number(this.value))" class="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-slate-200 font-mono">
            ${[4, 5, 6, 8].map(n => `<option value="${n}" ${profile.settings.count === n ? 'selected' : ''}>${n} bài / ngày</option>`).join("")}
          </select>
          <select onchange="updateDailySetting('mode', this.value)" class="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-slate-200 font-mono">
            <option value="elo-scaled" ${profile.settings.mode === 'elo-scaled' ? 'selected' : ''}>Theo Elo hiện tại (${profile.elo})</option>
            <option value="open-ladder" ${profile.settings.mode === 'open-ladder' ? 'selected' : ''}>Toàn dải (800 → 2600)</option>
            <option value="boss-hard" ${profile.settings.mode === 'boss-hard' ? 'selected' : ''}>Boss Kiến Thức (1900+)</option>
          </select>
          <button onclick="updateDailySetting('onlyCodeforces', ${!profile.settings.onlyCodeforces})" class="px-3 py-2 rounded-xl text-xs font-mono border cursor-pointer ${profile.settings.onlyCodeforces ? 'bg-indigo-600/20 border-indigo-500/50 text-indigo-300' : 'bg-slate-900 border-slate-700 text-slate-300'}">
            ${profile.settings.onlyCodeforces ? '🎯 Chỉ Codeforces' : '🌐 Mọi nền tảng'}
          </button>
          <button onclick="rerollDailyContest()" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-slate-800 hover:bg-slate-700 text-white border border-slate-600 cursor-pointer">
            🎲 Random Contest Mới
          </button>
          <button onclick="submitDailyContest()" ${contest.submitted ? 'disabled' : ''} class="px-4 py-2 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-500 disabled:opacity-40 text-white shadow-lg shadow-emerald-600/25 cursor-pointer">
            🏁 Nộp Contest & Tính Elo
          </button>
        </div>
      </div>

      <!-- Contest Problems Table -->
      ${(() => {
        const spots = contest.problems.filter(p => p.knowledgeSpot).map((p, i) => ({ letter: String.fromCharCode(65 + contest.problems.indexOf(p)), ...p.knowledgeSpot }));
        const totalTopics = (state.data.knowledge_topics || []).length || 95;
        const learnedCount = (profile.learnedKnowledge || []).length;
        if (!spots.length) return "";
        return `
          <div class="mt-4 mb-2 p-4 rounded-xl bg-gradient-to-r from-indigo-950/60 via-purple-950/40 to-slate-900/70 border border-indigo-500/30">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-2">
              <div class="text-xs font-bold text-indigo-300 flex items-center gap-2">
                <span>🧠 KIẾN THỨC MỚI HÔM NAY (CHÈN VÀO ${spots.length} BÀI KHÓ CUỐI CONTEST)</span>
              </div>
              <span class="text-[11px] font-mono text-purple-300">Đã tích lũy: <strong>${learnedCount} / ${totalTopics}</strong> chủ đề</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5">
              ${spots.map(sp => {
                const isLearned = (profile.learnedKnowledge || []).includes(sp.topic_id);
                return `
                  <div class="p-3 rounded-lg bg-slate-950/70 border ${isLearned ? 'border-emerald-500/40' : 'border-purple-500/30'} flex flex-col justify-between gap-2">
                    <div>
                      <div class="flex items-center justify-between gap-2">
                        <span class="text-xs font-bold text-white">Bài ${sp.letter}: <span class="text-purple-300">[${sp.topic_id}] ${sp.topic}</span></span>
                      </div>
                      <p class="text-[11px] text-slate-300 mt-1 leading-relaxed">💡 <strong>Trọng tâm:</strong> ${sp.focus}</p>
                    </div>
                    <div class="flex items-center justify-between gap-2 pt-1 border-t border-slate-800/80">
                      ${sp.sampleUrl ? `<a href="${sp.sampleUrl}" target="_blank" rel="noopener noreferrer" class="text-[11px] font-mono text-cyan-300 hover:underline truncate">📘 Bài mẫu: ${sp.sampleTitle}${sp.sampleRating ? ` (${sp.sampleRating})` : ''} ↗</a>` : '<span></span>'}
                      <button onclick="toggleKnowledgeLearned('${sp.topic_id}')" class="px-2.5 py-1 rounded text-[11px] font-semibold shrink-0 cursor-pointer ${isLearned ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40' : 'bg-purple-600/25 hover:bg-purple-600/40 text-purple-200 border border-purple-500/40'}">
                        ${isLearned ? '✅ Đã nắm' : '📖 Đánh dấu đã học'}
                      </button>
                    </div>
                  </div>
                `;
              }).join("")}
            </div>
          </div>
        `;
      })()}
      <div class="divide-y divide-slate-800/80 mt-2">
        ${contest.problems.map((p, idx) => {
          const letter = String.fromCharCode(65 + idx);
          const pRank = getCfRank(p.rating);
          const pExp = Math.round(expectedScore(profile.elo, p.rating) * 100);
          const ks = p.knowledgeSpot;
          return `
            <div class="py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div class="flex items-start sm:items-center gap-3.5">
                <div class="w-9 h-9 rounded-xl ${ks ? 'bg-purple-950/70 border-purple-500/50 text-purple-300' : 'bg-slate-900 border-slate-700 text-indigo-400'} border flex items-center justify-center font-mono font-black shrink-0">
                  ${letter}
                </div>
                <div>
                  <div class="flex items-center gap-2 flex-wrap">
                    <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="text-sm font-bold text-white hover:text-indigo-400 transition-colors">
                      ${p.title}
                    </a>
                    <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">${p.platform}</span>
                    ${(!profile.blindMode || (profile.revealedHints || {})[p.id]) ? `
                      <span class="text-[11px] font-mono font-bold px-2 py-0.5 rounded" style="color:${pRank.color}; background:${pRank.bg}; border:1px solid ${pRank.border}">
                        ${p.rating}
                      </span>
                      <span class="text-[11px] font-mono text-slate-500" title="Xác suất AC kỳ vọng ở Elo ${profile.elo}">(${pExp}% kỳ vọng)</span>
                    ` : `<span class="text-[11px] font-mono px-2 py-0.5 rounded bg-slate-900 text-slate-500 border border-slate-800">🔒 Blind Rating</span>`}
                    ${ks ? `<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-purple-500/20 text-purple-300 border border-purple-500/40">🧠 Kiến thức mới: ${ks.topic_id}</span>` : ''}
                  </div>
                  <div class="flex flex-wrap gap-1 mt-1">
                    ${(!profile.blindMode || (profile.revealedHints || {})[p.id]) ? (p.tags || []).slice(0, 4).map(t => `<span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-900 text-slate-400 border border-slate-800">${t}</span>`).join("") : '<span class="text-[10px] text-slate-500 font-mono">🙈 Tag đang ẩn (bấm 💡 Mở Gợi ý để xem)</span>'}
                  </div>
                  ${ks ? `<div class="text-[11px] text-purple-200/90 mt-1.5 bg-purple-950/30 border border-purple-500/20 rounded-lg px-2.5 py-1">🧠 <strong>${ks.topic}</strong> — ${ks.focus}${ks.sampleUrl ? ` (<a href="${ks.sampleUrl}" target="_blank" rel="noopener noreferrer" class="text-cyan-300 hover:underline">Bài mẫu luyện kèm: ${ks.sampleTitle} ↗</a>)` : ''}</div>` : ''}
                </div>
              </div>
              <div class="flex items-center gap-1.5 shrink-0 flex-wrap">
                ${profile.blindMode && !(profile.revealedHints || {})[p.id] ? `<button onclick="revealProblemHint('${String(p.id).replace(/'/g, "\\'")}')" class="game-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-amber-500/15 border border-amber-500/40 text-amber-300 cursor-pointer">💡 Gợi ý</button>` : ''}
                ${!contest.submitted ? `<button onclick="rerollSingleProblem(${idx})" class="game-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-300 cursor-pointer" title="Đổi riêng bài này">🎲 Đổi bài</button>` : ''}
                <button onclick="setDailyProblemStatus(${idx}, 'ac')" class="game-btn px-3 py-1.5 rounded-lg text-xs font-bold border cursor-pointer transition-all ${p.status === 'ac' ? 'bg-emerald-500/25 border-emerald-500 text-emerald-300' : 'bg-slate-900 border-slate-700 text-slate-400 hover:text-white'}">
                  ✅ AC
                </button>
                <button onclick="setDailyProblemStatus(${idx}, 'wa')" class="game-btn px-3 py-1.5 rounded-lg text-xs font-bold border cursor-pointer transition-all ${p.status === 'wa' ? 'bg-rose-500/25 border-rose-500 text-rose-300' : 'bg-slate-900 border-slate-700 text-slate-400 hover:text-white'}">
                  ❌ Chưa AC
                </button>
                <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="game-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-indigo-600/20 hover:bg-indigo-600/40 text-indigo-300 border border-indigo-500/40">
                  Mở đề ↗
                </a>
              </div>
            </div>
          `;
        }).join("")}
      </div>
    </div>

    <!-- Personal Leaderboard (Competing Against Yourself) -->
    <div class="glass-card rounded-2xl p-5 sm:p-6 border border-slate-800">
      <div class="flex items-center justify-between mb-4">
        <div>
          <h3 class="text-lg font-extrabold text-white">🏆 Bảng Xếp Hạng Với Chính Bản Thân (Hall of Fame)</h3>
          <p class="text-xs text-slate-400">So sánh phong độ (Performance Rating), số bài AC và mức tăng Elo qua từng ngày luyện tập.</p>
        </div>
        <span class="text-xs font-mono text-slate-400">${leaderboard.length} phiên đấu</span>
      </div>

      ${leaderboard.length === 0 ? `
        <div class="text-center py-8 bg-slate-950/50 rounded-xl border border-dashed border-slate-800 text-slate-400 text-sm">
          Chưa có phiên contest nào được nộp. Hãy giải các bài ở trên, bấm <strong>✅ AC</strong> và nhấn <strong>🏁 Nộp Contest & Tính Elo</strong> để ghi danh lên bảng xếp hạng của chính bạn!
        </div>
      ` : `
        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs font-mono">
            <thead class="text-slate-400 border-b border-slate-800">
              <tr>
                <th class="py-2.5 px-3">Hạng</th>
                <th class="py-2.5 px-3">Ngày</th>
                <th class="py-2.5 px-3">Kết quả</th>
                <th class="py-2.5 px-3">Performance</th>
                <th class="py-2.5 px-3">Elo Trước → Sau</th>
                <th class="py-2.5 px-3">Thời gian</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60">
              ${leaderboard.map((h, i) => {
                const medal = i === 0 ? "🥇" : (i === 1 ? "🥈" : (i === 2 ? "🥉" : `#${i + 1}`));
                const pRank = getCfRank(h.performance);
                const afterRank = getCfRank(h.eloAfter);
                const dSign = h.delta >= 0 ? "+" : "";
                const dCol = h.delta > 0 ? "text-emerald-400" : (h.delta < 0 ? "text-rose-400" : "text-slate-400");
                return `
                  <tr class="hover:bg-slate-900/50">
                    <td class="py-2.5 px-3 font-bold text-white">${medal}</td>
                    <td class="py-2.5 px-3 text-slate-300">${h.date}</td>
                    <td class="py-2.5 px-3 text-white font-semibold">${h.solvedCount} / ${h.totalProblems} AC</td>
                    <td class="py-2.5 px-3 font-bold" style="color:${pRank.color}">${h.performance} (${pRank.short})</td>
                    <td class="py-2.5 px-3">
                      <span class="text-slate-400">${h.eloBefore}</span> →
                      <span class="font-bold" style="color:${afterRank.color}">${h.eloAfter}</span>
                      <span class="${dCol} ml-1">(${dSign}${h.delta})</span>
                    </td>
                    <td class="py-2.5 px-3 text-slate-400">${formatDuration(h.durationSec || 0)}</td>
                  </tr>
                `;
              }).join("")}
            </tbody>
          </table>
        </div>
      `}
    </div>
  `;

  if (dailyTimerInterval) clearInterval(dailyTimerInterval);
  if (!contest.submitted) {
    dailyTimerInterval = setInterval(() => {
      const timerEl = document.getElementById("daily-contest-timer");
      if (timerEl) {
        timerEl.textContent = `⏱️ ${formatDuration((Date.now() - contest.startedAt) / 1000)}`;
      }
    }, 1000);
  }
}

window.setDailyProblemStatus = function(idx, newStatus) {
  const profile = loadEloProfile();
  if (!profile.currentContest || profile.currentContest.submitted) return;
  const prob = profile.currentContest.problems[idx];
  if (!prob) return;
  prob.status = prob.status === newStatus ? "pending" : newStatus;
  if (prob.status === "ac") {
    state.solvedProblems.add(prob.id || prob.url);
    localStorage.setItem("cp_solved_problems", JSON.stringify([...state.solvedProblems]));
  }
  saveEloProfile(profile);
  renderDailyContest();
};

window.updateDailySetting = function(key, val) {
  const profile = loadEloProfile();
  profile.settings[key] = val;
  profile.currentContest = generateDailyContest(profile, (profile.currentContest?.seedOffset || 0) + 1);
  saveEloProfile(profile);
  renderDailyContest();
};

window.rerollDailyContest = function() {
  const profile = loadEloProfile();
  const nextOffset = (profile.currentContest?.seedOffset || 0) + 1;
  profile.currentContest = generateDailyContest(profile, nextOffset);
  saveEloProfile(profile);
  renderDailyContest();
  showToast("🎲 Đã random bộ đề contest mới (khó dần)!");
};

window.submitDailyContest = function() {
  const profile = loadEloProfile();
  const contest = profile.currentContest;
  if (!contest || contest.submitted) return;

  const outcome = computeContestEloOutcome(profile.elo, contest.problems, profile.history.length);
  const durationSec = Math.round((Date.now() - contest.startedAt) / 1000);
  const today = getTodayDateStr();

  if (profile.lastContestDate !== today) {
    const yesterday = new Date();
    yesterday.setDate(yesterday.getDate() - 1);
    const yStr = `${yesterday.getFullYear()}-${String(yesterday.getMonth() + 1).padStart(2, "0")}-${String(yesterday.getDate()).padStart(2, "0")}`;
    profile.streak = (profile.lastContestDate === yStr) ? profile.streak + 1 : 1;
    profile.lastContestDate = today;
  }

  profile.history.push({
    id: `${today}-${Date.now()}`,
    date: today,
    mode: contest.mode,
    solvedCount: outcome.solvedCount,
    totalProblems: contest.problems.length,
    eloBefore: profile.elo,
    eloAfter: outcome.newElo,
    delta: outcome.delta,
    performance: outcome.performance,
    durationSec
  });

  profile.elo = outcome.newElo;
  profile.peakElo = Math.max(profile.peakElo, outcome.newElo);
  contest.submitted = true;
  saveEloProfile(profile);
  renderDailyContest();

  const dSign = outcome.delta >= 0 ? "+" : "";
  showToast(`🏁 Đã nộp! Elo: ${outcome.newElo} (${dSign}${outcome.delta}) | Perf: ${outcome.performance}`);
};

window.exportEloProfile = function() {
  const profile = loadEloProfile();
  const blob = new Blob([JSON.stringify(profile, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `cp_elo_backup_${getTodayDateStr()}.json`;
  a.click();
  showToast("💾 Đã tải xuống file sao lưu Elo!");
};

window.toggleKnowledgeLearned = function(topicId) {
  const profile = loadEloProfile();
  const list = profile.learnedKnowledge || [];
  const idx = list.indexOf(topicId);
  if (idx >= 0) {
    list.splice(idx, 1);
  } else {
    list.push(topicId);
    showToast(`🧠 Đã đánh dấu nắm vững chủ đề ${topicId}!`);
  }
  profile.learnedKnowledge = list;
  saveEloProfile(profile);
  renderDailyContest();
};

window.resetEloProfile = function() {
  if (!confirm("Bạn có chắc muốn reset Elo về 800 và xóa lịch sử bảng xếp hạng?")) return;
  localStorage.removeItem(ELO_STORAGE_KEY);
  renderDailyContest();
  showToast("↺ Đã reset Elo về 800 (Newbie)!");
};

// ==========================================
// 📊 TAB 7: STATS (EXISTING)
// ==========================================
function renderStats() {
  if (!el.statsContainer) return;
  const stats = state.data.stats || {};
  el.statsContainer.innerHTML = `
    <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
      <div class="glass-card rounded-2xl p-5 border border-slate-800">
        <h3 class="text-sm font-bold text-white mb-3">Codeforces Submissions</h3>
        <div class="text-3xl font-black font-mono text-emerald-400">${stats.total_cf_solved || 614}</div>
        <p class="text-xs text-slate-400 mt-1">Bài đã AC trên tổng số ${stats.total_cf_submissions || 1553} lượt nộp</p>
      </div>
      <div class="glass-card rounded-2xl p-5 border border-slate-800">
        <h3 class="text-sm font-bold text-white mb-3">Ladder 16 Completion</h3>
        <div class="text-3xl font-black font-mono text-amber-400">${stats.ladder16_solved || 69} / 100</div>
        <p class="text-xs text-slate-400 mt-1">Đạt 69% tiến độ Ladder 16 Codeforces</p>
      </div>
      <div class="glass-card rounded-2xl p-5 border border-slate-800">
        <h3 class="text-sm font-bold text-white mb-3">Hard Problems Needing Review</h3>
        <div class="text-3xl font-black font-mono text-rose-400">${stats.hard_review_count || 137}</div>
        <p class="text-xs text-slate-400 mt-1">Rating 1600 - 2800 giải &ge; 2 tháng trước</p>
      </div>
    </div>
  `;
}

window.selectArcadeMode = function(count, mode) {
  const profile = loadEloProfile();
  profile.settings.count = count;
  profile.settings.mode = mode;
  profile.currentContest = generateDailyContest(profile, (profile.currentContest?.seedOffset || 0) + 1);
  saveEloProfile(profile);
  renderDailyContest();
  showToast(`🕹️ Đã chuyển sang chế độ ${mode === 'boss-hard' ? 'Boss Kiến Thức (1900+)' : `${count} bài`}!`);
};

window.toggleBlindMode = function() {
  const profile = loadEloProfile();
  profile.blindMode = !profile.blindMode;
  saveEloProfile(profile);
  renderDailyContest();
  showToast(profile.blindMode ? "🙈 Đã bật Blind Mode (giấu Tag & Rating)!" : "👁️ Đã tắt Blind Mode!");
};

window.revealProblemHint = function(probId) {
  const profile = loadEloProfile();
  profile.revealedHints = profile.revealedHints || {};
  profile.revealedHints[probId] = true;
  saveEloProfile(profile);
  renderDailyContest();
};

window.rerollSingleProblem = function(idx) {
  const profile = loadEloProfile();
  const contest = profile.currentContest;
  if (!contest || contest.submitted || !contest.problems[idx]) return;
  const oldProb = contest.problems[idx];
  const usedUrls = new Set(contest.problems.map(p => p.url));
  const pool = getEligiblePool(profile.settings.onlyCodeforces);
  let candidates = pool.filter(p => !usedUrls.has(p.url) && Math.abs((p.rating || 1500) - (oldProb.rating || 1500)) <= 100);
  if (!candidates.length) candidates = pool.filter(p => !usedUrls.has(p.url));
  if (!candidates.length) return;
  const pick = candidates[Math.floor(Math.random() * candidates.length)];
  contest.problems[idx] = {
    id: pick.id || pick.url,
    title: pick.title || pick.url,
    url: pick.url,
    platform: pick.platform || "CP",
    rating: pick.rating || 1500,
    tags: pick.tags || [],
    status: "pending",
    knowledgeSpot: oldProb.knowledgeSpot || null
  };
  contest.problems.sort((a, b) => (a.rating || 0) - (b.rating || 0));
  saveEloProfile(profile);
  renderDailyContest();
  showToast(`🎲 Đã đổi bài mới thay cho ${oldProb.title}!`);
};

window.claimDailyQuest = function(questId, xpReward, eloBonus) {
  const profile = loadEloProfile();
  profile.claimedQuests = profile.claimedQuests || {};
  if (profile.claimedQuests[questId]) return;
  profile.claimedQuests[questId] = true;
  profile.xp = (profile.xp || 0) + xpReward;
  profile.elo = Math.max(400, profile.elo + eloBonus);
  profile.peakElo = Math.max(profile.peakElo, profile.elo);
  saveEloProfile(profile);
  renderDailyContest();
  showToast(`🎁 Nhận thưởng thành công: +${xpReward} XP & +${eloBonus} Elo!`);
};

window.openProfileModal = function() {
  const modal = document.getElementById("profile-modal");
  if (!modal) return;
  const profile = loadEloProfile();
  const nameEl = document.getElementById("cfg-display-name");
  const handleEl = document.getElementById("cfg-cf-handle");
  const targetEl = document.getElementById("cfg-target-rank");
  const eloEl = document.getElementById("cfg-elo-input");
  const resEl = document.getElementById("cf-sync-result");
  if (nameEl) nameEl.value = profile.displayName || "Deruck Phung";
  if (handleEl) handleEl.value = profile.cfHandle || "DeruckLoveNewTechnology";
  if (targetEl) targetEl.value = String(profile.targetRank || 1900);
  if (eloEl) eloEl.value = String(profile.elo || 800);
  if (resEl) resEl.textContent = profile.cfLiveStats ? `Lần sync gần nhất: ${profile.cfLiveStats.handle} (CF Rating: ${profile.cfLiveStats.rating}, Max: ${profile.cfLiveStats.maxRating})` : "";
  modal.classList.remove("hidden");
  modal.classList.add("flex");
};

window.closeProfileModal = function() {
  const modal = document.getElementById("profile-modal");
  if (!modal) return;
  modal.classList.add("hidden");
  modal.classList.remove("flex");
};

window.saveProfileModal = function() {
  const profile = loadEloProfile();
  const nameEl = document.getElementById("cfg-display-name");
  const handleEl = document.getElementById("cfg-cf-handle");
  const targetEl = document.getElementById("cfg-target-rank");
  const eloEl = document.getElementById("cfg-elo-input");
  if (nameEl && nameEl.value.trim()) profile.displayName = nameEl.value.trim();
  if (handleEl && handleEl.value.trim()) profile.cfHandle = handleEl.value.trim();
  if (targetEl) profile.targetRank = Number(targetEl.value) || 1900;
  if (eloEl && !isNaN(Number(eloEl.value))) {
    profile.elo = Math.max(400, Number(eloEl.value));
    profile.peakElo = Math.max(profile.peakElo, profile.elo);
  }
  saveEloProfile(profile);
  closeProfileModal();
  renderDailyContest();
  showToast("✅ Đã lưu thông tin cá nhân mới!");
};

window.syncCodeforcesLive = async function() {
  const handleEl = document.getElementById("cfg-cf-handle");
  const resEl = document.getElementById("cf-sync-result");
  const btn = document.getElementById("btn-sync-cf");
  const handle = (handleEl ? handleEl.value.trim() : "") || "DeruckLoveNewTechnology";
  if (btn) btn.disabled = true;
  if (resEl) resEl.textContent = `⏳ Đang đồng bộ Codeforces API cho ${handle}...`;
  try {
    const [infoRes, subRes] = await Promise.all([
      fetch(`https://codeforces.com/api/user.info?handles=${encodeURIComponent(handle)}`),
      fetch(`https://codeforces.com/api/user.status?handle=${encodeURIComponent(handle)}&from=1&count=300`)
    ]);
    const infoJson = await infoRes.json();
    const subJson = await subRes.json();
    if (infoJson.status !== "OK") throw new Error(infoJson.comment || "Không tìm thấy handle Codeforces");
    const user = infoJson.result[0];
    const profile = loadEloProfile();
    profile.cfHandle = user.handle || handle;
    profile.cfLiveStats = {
      handle: user.handle,
      rating: user.rating || 0,
      maxRating: user.maxRating || 0,
      rank: user.rank || "unrated",
      syncedAt: new Date().toISOString()
    };

    let newlyMarked = 0;
    if (subJson.status === "OK" && Array.isArray(subJson.result)) {
      const acSet = new Set();
      subJson.result.forEach(s => {
        if (s.verdict === "OK" && s.problem && s.problem.contestId && s.problem.index) {
          acSet.add(`CF-${s.problem.contestId}${s.problem.index}`);
          acSet.add(`${s.problem.contestId}/${s.problem.index}`);
        }
      });
      if (profile.currentContest && !profile.currentContest.submitted) {
        profile.currentContest.problems.forEach(p => {
          const matched = acSet.has(p.id) || [...acSet].some(k => k.includes("/") && (p.url || "").includes(k));
          if (matched && p.status !== "ac") {
            p.status = "ac";
            newlyMarked++;
          }
        });
      }
      if (el.statSolvedCf && acSet.size > 0) {
        el.statSolvedCf.textContent = `${Math.max(Number(el.statSolvedCf.textContent) || 615, acSet.size / 2)}`;
      }
    }

    saveEloProfile(profile);
    if (resEl) resEl.textContent = `✅ Sync OK: ${user.handle} | Rating: ${user.rating || "Unrated"} (Max: ${user.maxRating || 0}) | Tự động chấm ${newlyMarked} bài AC!`;
    renderDailyContest();
    showToast(`⚡ Đã đồng bộ Codeforces (${user.handle})!`);
  } catch (err) {
    console.error("CF Sync failed:", err);
    if (resEl) resEl.textContent = `❌ Lỗi sync: ${err.message}`;
    showToast(`❌ Lỗi đồng bộ CF: ${err.message}`, "error");
  } finally {
    if (btn) btn.disabled = false;
  }
};

window.importEloProfile = function(event) {
  const file = event.target.files && event.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const parsed = JSON.parse(String(reader.result));
      if (typeof parsed.elo !== "number") throw new Error("File JSON không hợp lệ");
      localStorage.setItem(ELO_STORAGE_KEY, JSON.stringify(parsed));
      closeProfileModal();
      renderDailyContest();
      showToast("📥 Đã khôi phục dữ liệu Elo & Bảng xếp hạng thành công!");
    } catch (err) {
      showToast(`❌ Lỗi nhập JSON: ${err.message}`, "error");
    }
  };
  reader.readAsText(file);
};

// Start application
document.addEventListener("DOMContentLoaded", initApp);
