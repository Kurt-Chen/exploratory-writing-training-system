import { goals, scenarios, techniques } from "./data/techniques.js";
import { principles } from "./data/principles.js";
import { getGuidance } from "./data/guidance.js";
import { renderTechniqueDiagram } from "./data/diagrams.js";
import { clearSessions, deleteSession, loadSessions, saveSession } from "./storage.js";

const state = {
  view: "library",
  query: "",
  scenario: "全部",
  goal: "全部",
  activeId: techniques[0].id,
  sessions: loadSessions(),
  exercise: null,
};

const app = document.querySelector("#app");

function activeTechnique() {
  return techniques.find((technique) => technique.id === state.activeId) || techniques[0];
}

function filteredTechniques() {
  const query = state.query.trim().toLowerCase();
  return techniques.filter((technique) => {
    const haystack = [
      technique.name,
      technique.summary,
      technique.when,
      technique.scenario,
      technique.chapter,
      technique.tags.join(" "),
      technique.prompts.join(" "),
    ].join(" ").toLowerCase();
    const matchesQuery = !query || haystack.includes(query);
    const matchesScenario = state.scenario === "全部" || technique.scenario === state.scenario;
    const matchesGoal = state.goal === "全部" || technique.tags.includes(state.goal);
    return matchesQuery && matchesScenario && matchesGoal;
  });
}

function formatDate(value) {
  return new Intl.DateTimeFormat("zh-CN", {
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(value));
}

function setView(view) {
  state.view = view;
  render();
}

function startExercise(id) {
  const technique = techniques.find((item) => item.id === id);
  state.activeId = id;
  state.view = "practice";
  state.exercise = {
    techniqueId: id,
    secondsLeft: (technique?.duration || 6) * 60,
    running: false,
    timer: null,
    draft: "",
    title: "",
    reflections: {},
  };
  render();
}

function toggleTimer() {
  if (!state.exercise) return;
  state.exercise.running = !state.exercise.running;
  if (state.exercise.running) {
    state.exercise.timer = window.setInterval(() => {
      if (!state.exercise) return;
      state.exercise.secondsLeft = Math.max(0, state.exercise.secondsLeft - 1);
      if (state.exercise.secondsLeft === 0) {
        window.clearInterval(state.exercise.timer);
        state.exercise.running = false;
      }
      renderTimer();
    }, 1000);
  } else {
    window.clearInterval(state.exercise.timer);
  }
  renderTimer();
}

function resetTimer() {
  const technique = activeTechnique();
  if (!state.exercise) return;
  window.clearInterval(state.exercise.timer);
  state.exercise.secondsLeft = technique.duration * 60;
  state.exercise.running = false;
  renderTimer();
}

function timerText(seconds) {
  const minutes = String(Math.floor(seconds / 60)).padStart(2, "0");
  const rest = String(seconds % 60).padStart(2, "0");
  return `${minutes}:${rest}`;
}

function renderTimer() {
  const timer = document.querySelector("[data-timer]");
  const toggle = document.querySelector("[data-action='toggle-timer']");
  if (!timer || !toggle || !state.exercise) return;
  timer.textContent = timerText(state.exercise.secondsLeft);
  toggle.textContent = state.exercise.running ? "暂停" : "开始";
}

function completeExercise() {
  if (!state.exercise) return;
  const technique = activeTechnique();
  const draft = document.querySelector("#draft")?.value.trim() || "";
  const title = document.querySelector("#session-title")?.value.trim() || technique.name;
  const reflections = {};
  technique.reflection.forEach((question, index) => {
    reflections[question] = document.querySelector(`#reflection-${index}`)?.value.trim() || "";
  });
  if (!draft && !Object.values(reflections).some(Boolean)) {
    window.alert("先写下一点内容，再保存这次探索。");
    return;
  }
  window.clearInterval(state.exercise.timer);
  state.sessions = saveSession({
    id: crypto.randomUUID(),
    createdAt: new Date().toISOString(),
    techniqueId: technique.id,
    techniqueName: technique.name,
    title,
    draft,
    reflections,
  });
  state.exercise = null;
  state.view = "history";
  render();
}

function navButton(view, label) {
  return `<button class="nav-button ${state.view === view ? "active" : ""}" data-view="${view}">${label}</button>`;
}

function renderShell(content) {
  app.innerHTML = `
    <div class="app-shell">
      <aside class="sidebar">
        <div>
          <p class="eyebrow">Exploratory Writing</p>
          <h1>探索性写作训练</h1>
          <p class="sidebar-copy">用短时间写作把混沌想法变成可观察、可追问、可行动的材料。</p>
        </div>
        <nav class="nav">
          ${navButton("principles", "原理")}
          ${navButton("library", "技巧库")}
          ${navButton("diagrams", "图解")}
          ${navButton("practice", "当前练习")}
          ${navButton("history", "练习历史")}
        </nav>
        <div class="privacy-note">
          <strong>本地保存</strong>
          <span>练习记录只写入当前浏览器的 localStorage。</span>
        </div>
      </aside>
      <main class="main">${content}</main>
    </div>
  `;
  bindGlobalEvents();
}

function renderFilters() {
  return `
    <section class="toolbar" aria-label="技巧筛选">
      <label class="search-field">
        <span>搜索</span>
        <input type="search" value="${escapeHtml(state.query)}" placeholder="技巧、场景、提示词" data-input="query" />
      </label>
      <label>
        <span>场景</span>
        <select data-input="scenario">
          ${["全部", ...scenarios].map((item) => `<option ${state.scenario === item ? "selected" : ""}>${item}</option>`).join("")}
        </select>
      </label>
      <label>
        <span>目标</span>
        <select data-input="goal">
          ${["全部", ...goals].map((item) => `<option ${state.goal === item ? "selected" : ""}>${item}</option>`).join("")}
        </select>
      </label>
    </section>
  `;
}

function renderPrinciples() {
  renderShell(`
    <header class="page-header">
      <div>
        <p class="eyebrow">Principles</p>
        <h2>探索性写作为什么有效</h2>
      </div>
      <p>8 个原理，把书中的底层机制转成可练习的理解。</p>
    </header>
    <section class="principle-hero">
      <div>
        <p class="eyebrow">Core idea</p>
        <h3>不是先想清楚再写，而是通过写作把想法变清楚。</h3>
      </div>
      <p>探索性写作的重点不是产出漂亮文字，而是创造一个低压力、可观察、可追问的思考场。页面承接混乱，问题推动展开，复盘把发现变成下一步行动。</p>
    </section>
    <section class="principle-grid">
      ${principles.map(renderPrincipleCard).join("")}
    </section>
  `);
}

function renderPrincipleCard(principle) {
  const linkedTechnique = techniques.find((technique) => technique.id === principle.practiceLink);
  return `
    <article class="principle-card">
      <div>
        <p class="card-meta">${principle.subtitle}</p>
        <h3>${principle.title}</h3>
        <p>${principle.explanation}</p>
      </div>
      <div class="tag-row">${principle.useFor.map((item) => `<span>${item}</span>`).join("")}</div>
      <div class="detail-section">
        <h4>可以这样试</h4>
        <ul>${principle.prompts.map((prompt) => `<li>${prompt}</li>`).join("")}</ul>
      </div>
      <button class="primary-action" data-start="${principle.practiceLink}">用「${linkedTechnique?.name || "相关技巧"}」练习</button>
    </article>
  `;
}

function renderLibrary() {
  const list = filteredTechniques();
  const selected = activeTechnique();
  renderShell(`
    <header class="page-header">
      <div>
        <p class="eyebrow">Library</p>
        <h2>选择一个写作入口</h2>
      </div>
      <p>${list.length} 个技巧匹配当前筛选</p>
    </header>
    ${renderFilters()}
    <div class="library-grid">
      <section class="technique-list" aria-label="技巧列表">
        ${list.map(renderTechniqueCard).join("") || `<div class="empty-state">没有找到匹配的技巧。试试放宽筛选条件。</div>`}
      </section>
      <section class="detail-panel" aria-label="技巧详情">
        ${renderTechniqueDetail(selected)}
      </section>
    </div>
  `);
}

function renderTechniqueCard(technique) {
  return `
    <article class="technique-card ${technique.id === state.activeId ? "selected" : ""}" data-technique="${technique.id}">
      <div class="technique-card-top">
        ${renderTechniqueDiagram(technique.id, "small")}
        <div>
          <p class="card-meta">${technique.scenario} · ${technique.duration} 分钟</p>
          <h3>${technique.name}</h3>
          <p>${technique.summary}</p>
        </div>
      </div>
      <div class="tag-row">${technique.tags.map((tag) => `<span>${tag}</span>`).join("")}</div>
    </article>
  `;
}

function renderTechniqueDetail(technique) {
  const guidance = getGuidance(technique.id);
  return `
    ${renderTechniqueDiagram(technique.id)}
    <div class="detail-heading">
      <p class="eyebrow">${technique.chapter}</p>
      <h2>${technique.name}</h2>
      <p>${technique.when}</p>
      <button class="primary-action" data-start="${technique.id}">开始练习</button>
    </div>
    <div class="coach-note">
      <h3>开始前引导</h3>
      <p>${guidance.intro}</p>
      <p><strong>卡住时：</strong>${guidance.stuck}</p>
    </div>
    <div class="detail-section">
      <h3>练习步骤</h3>
      <ol>${technique.steps.map((step) => `<li>${step}</li>`).join("")}</ol>
    </div>
    <div class="detail-section">
      <h3>写作提示</h3>
      <div class="prompt-list">${technique.prompts.map((prompt) => `<button data-prompt="${escapeHtml(prompt)}">${prompt}</button>`).join("")}</div>
    </div>
    <div class="detail-section">
      <h3>可直接续写</h3>
      <div class="prompt-list">${guidance.starters.map((starter) => `<button data-prompt="${escapeHtml(starter)}">${starter}</button>`).join("")}</div>
    </div>
  `;
}

function renderDiagramGallery() {
  renderShell(`
    <header class="page-header">
      <div>
        <p class="eyebrow">Diagrams</p>
        <h2>技巧图解总览</h2>
      </div>
      <p>${techniques.length} 个技巧，每一个都有完整教学图解。</p>
    </header>
    <section class="diagram-gallery">
      ${techniques.map(renderDiagramGalleryItem).join("")}
    </section>
  `);
}

function renderDiagramGalleryItem(technique) {
  const guidance = getGuidance(technique.id);
  return `
    <article class="diagram-gallery-item">
      <div class="diagram-gallery-head">
        <div>
          <p class="card-meta">${technique.chapter} · ${technique.duration} 分钟</p>
          <h3>${technique.name}</h3>
          <p>${technique.summary}</p>
        </div>
        <button class="primary-action" data-start="${technique.id}">开始练习</button>
      </div>
      ${renderTechniqueDiagram(technique.id)}
      <div class="diagram-support-grid">
        <div class="coach-note">
          <h4>写作引导</h4>
          <p>${guidance.intro}</p>
        </div>
        <div class="detail-section compact-section">
          <h4>适用场景</h4>
          <div class="tag-row">
            <span>${technique.scenario}</span>
            ${technique.tags.map((tag) => `<span>${tag}</span>`).join("")}
          </div>
        </div>
      </div>
    </article>
  `;
}

function renderPractice() {
  const technique = activeTechnique();
  const guidance = getGuidance(technique.id);
  if (!state.exercise || state.exercise.techniqueId !== technique.id) {
    startExercise(technique.id);
    return;
  }
  renderShell(`
    <header class="page-header">
      <div>
        <p class="eyebrow">${technique.scenario}</p>
        <h2>${technique.name}</h2>
      </div>
      <div class="timer-box">
        <span data-timer>${timerText(state.exercise.secondsLeft)}</span>
        <button data-action="toggle-timer">${state.exercise.running ? "暂停" : "开始"}</button>
        <button data-action="reset-timer" aria-label="重置计时器">重置</button>
      </div>
    </header>
    <div class="practice-layout">
      <section class="writing-panel">
        ${renderTechniqueDiagram(technique.id)}
        <label>
          <span>本次标题</span>
          <input id="session-title" value="${escapeHtml(state.exercise.title)}" placeholder="${technique.name} · ${new Date().toLocaleDateString("zh-CN")}" />
        </label>
        <label class="draft-field">
          <span>写作区</span>
          <textarea id="draft" placeholder="${escapeHtml(technique.prompts[0])}">${escapeHtml(state.exercise.draft)}</textarea>
        </label>
      </section>
      <aside class="guide-panel">
        <div class="coach-note">
          <h3>写作引导</h3>
          <p>${guidance.intro}</p>
          <p><strong>卡住时：</strong>${guidance.stuck}</p>
        </div>
        <div class="detail-section">
          <h3>提示词</h3>
          <div class="prompt-list">${technique.prompts.map((prompt) => `<button data-insert-prompt="${escapeHtml(prompt)}">${prompt}</button>`).join("")}</div>
        </div>
        <div class="detail-section">
          <h3>续写句式</h3>
          <div class="prompt-list">${guidance.starters.map((starter) => `<button data-insert-prompt="${escapeHtml(starter)}">${starter}</button>`).join("")}</div>
        </div>
        <div class="detail-section">
          <h3>完成复盘</h3>
          ${technique.reflection.map((question, index) => `
            <label>
              <span>${question}</span>
              <textarea class="reflection-input" id="reflection-${index}" rows="3">${escapeHtml(state.exercise.reflections[question] || "")}</textarea>
            </label>
          `).join("")}
        </div>
        <button class="primary-action full-width" data-action="complete">保存练习</button>
      </aside>
    </div>
  `);
}

function renderHistory() {
  renderShell(`
    <header class="page-header">
      <div>
        <p class="eyebrow">History</p>
        <h2>练习历史</h2>
      </div>
      <button class="quiet-action" data-action="clear-history" ${state.sessions.length ? "" : "disabled"}>清空历史</button>
    </header>
    <section class="history-list">
      ${state.sessions.map(renderSession).join("") || `<div class="empty-state">还没有练习记录。去技巧库开始第一次探索。</div>`}
    </section>
  `);
}

function renderSession(session) {
  const reflectionText = Object.entries(session.reflections)
    .filter(([, answer]) => answer)
    .map(([question, answer]) => `<dt>${question}</dt><dd>${escapeHtml(answer)}</dd>`)
    .join("");
  return `
    <article class="history-card">
      <div class="history-head">
        <div>
          <p class="card-meta">${formatDate(session.createdAt)} · ${session.techniqueName}</p>
          <h3>${escapeHtml(session.title)}</h3>
        </div>
        <button class="icon-action" title="删除记录" data-delete="${session.id}">删除</button>
      </div>
      ${session.draft ? `<p class="draft-preview">${escapeHtml(session.draft)}</p>` : ""}
      ${reflectionText ? `<dl>${reflectionText}</dl>` : ""}
    </article>
  `;
}

function bindGlobalEvents() {
  document.querySelectorAll("[data-view]").forEach((button) => {
    button.addEventListener("click", () => setView(button.dataset.view));
  });
  document.querySelectorAll("[data-technique]").forEach((card) => {
    card.addEventListener("click", () => {
      state.activeId = card.dataset.technique;
      renderLibrary();
    });
  });
  document.querySelectorAll("[data-start]").forEach((button) => {
    button.addEventListener("click", () => startExercise(button.dataset.start));
  });
  document.querySelector("[data-input='query']")?.addEventListener("input", (event) => {
    state.query = event.target.value;
    renderLibrary();
  });
  document.querySelector("[data-input='scenario']")?.addEventListener("change", (event) => {
    state.scenario = event.target.value;
    renderLibrary();
  });
  document.querySelector("[data-input='goal']")?.addEventListener("change", (event) => {
    state.goal = event.target.value;
    renderLibrary();
  });
  document.querySelector("[data-action='toggle-timer']")?.addEventListener("click", toggleTimer);
  document.querySelector("[data-action='reset-timer']")?.addEventListener("click", resetTimer);
  document.querySelector("[data-action='complete']")?.addEventListener("click", completeExercise);
  document.querySelector("[data-action='clear-history']")?.addEventListener("click", () => {
    if (window.confirm("确认清空所有本地练习历史？")) {
      state.sessions = clearSessions();
      renderHistory();
    }
  });
  document.querySelectorAll("[data-delete]").forEach((button) => {
    button.addEventListener("click", () => {
      state.sessions = deleteSession(button.dataset.delete);
      renderHistory();
    });
  });
  document.querySelectorAll("[data-insert-prompt]").forEach((button) => {
    button.addEventListener("click", () => {
      const draft = document.querySelector("#draft");
      if (!draft) return;
      draft.value = `${draft.value}${draft.value ? "\n\n" : ""}${button.dataset.insertPrompt}\n`;
      draft.focus();
    });
  });
  document.querySelector("#draft")?.addEventListener("input", (event) => {
    if (state.exercise) state.exercise.draft = event.target.value;
  });
  document.querySelector("#session-title")?.addEventListener("input", (event) => {
    if (state.exercise) state.exercise.title = event.target.value;
  });
  document.querySelectorAll(".reflection-input").forEach((input, index) => {
    input.addEventListener("input", (event) => {
      const question = activeTechnique().reflection[index];
      if (state.exercise) state.exercise.reflections[question] = event.target.value;
    });
  });
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function render() {
  if (state.view === "principles") renderPrinciples();
  if (state.view === "library") renderLibrary();
  if (state.view === "diagrams") renderDiagramGallery();
  if (state.view === "practice") renderPractice();
  if (state.view === "history") renderHistory();
}

render();
