"use strict";

// Set after a public GitHub repository exists. See the release instructions.
const publishedRepository = "";
const projectSource = publishedRepository || ".";
const commands = {
  local: `npx skills add ${projectSource} --skill silent-ui`,
  global: `npx skills add ${projectSource} --skill silent-ui -g`,
};

for (const command of document.querySelectorAll("[data-command]")) {
  command.textContent = commands[command.dataset.command];
}

if (/^[A-Za-z0-9-]+\/[A-Za-z0-9._-]+$/.test(publishedRepository)) {
  for (const link of document.querySelectorAll("[data-repository-link]")) {
    link.href = `https://github.com/${publishedRepository}`;
    link.hidden = false;
  }
  document.querySelector(".command-note").textContent = "Run from the project where you use your coding agent.";
  document.querySelector("#install-title + p").textContent =
    "Install into a project or make the skill available across projects.";
}

const root = document.documentElement;
const themeButton = document.querySelector("#theme");
const systemTheme = window.matchMedia("(prefers-color-scheme: dark)");

function showingDark() {
  return root.dataset.theme ? root.dataset.theme === "dark" : systemTheme.matches;
}

function syncThemeButton() {
  themeButton.setAttribute("aria-pressed", String(showingDark()));
}

themeButton.addEventListener("click", () => {
  root.dataset.theme = showingDark() ? "light" : "dark";
  try {
    localStorage.setItem("silent-ui-theme", root.dataset.theme);
  } catch {
    // The current page still reflects the chosen theme.
  }
  syncThemeButton();
});
systemTheme.addEventListener("change", syncThemeButton);
syncThemeButton();

const copyFeedback = document.querySelector("#copy-feedback");
const manualCopy = document.querySelector("#copy-manual");
const copyField = document.querySelector("#copy-field");
const copyTimers = new WeakMap();

for (const button of document.querySelectorAll("[data-copy]")) {
  const actionName = button.getAttribute("aria-label");
  function showCopyState(label) {
    button.textContent = label;
    button.setAttribute("aria-label", actionName.replace(/^Copy/, label));
  }

  button.addEventListener("click", async () => {
    const command = commands[button.dataset.copy];
    clearTimeout(copyTimers.get(button));
    try {
      await navigator.clipboard.writeText(command);
      manualCopy.hidden = true;
      copyFeedback.textContent = "Installation command copied.";
      showCopyState("Copied");
      copyTimers.set(button, setTimeout(() => showCopyState("Copy"), 1600));
    } catch {
      copyField.value = command;
      manualCopy.hidden = false;
      copyFeedback.textContent = "Clipboard is unavailable. Copy the selected command.";
      showCopyState("Select");
      copyField.focus();
      copyField.select();
    }
  });
}

const demo = document.querySelector("#demo");
const example = document.querySelector("#example");
const comparisonNote = document.querySelector("#comparison-note");
const exampleState = { gallery: 0, dashboard: "week", editor: "square", landing: false, portfolio: 0, search: "" };
const scenes = [
  { name: "Ochre Ridge", region: "North trail", file: "ochre" },
  { name: "Juniper Pass", region: "West trail", file: "juniper" },
  { name: "Stillwater", region: "Lakeside trail", file: "stillwater" },
];
const projects = [
  { name: "Type in Transit", detail: "A set of wayfinding posters using condensed type and repeated color blocks.", credit: "Sample project · lettering and layout" },
  { name: "Field Notes", detail: "An editorial exercise that pairs landscape illustrations with short walking routes.", credit: "Sample project · direction and illustration" },
];
const books = ["The Left Hand of Darkness", "The Dispossessed", "A Wizard of Earthsea", "The Lathe of Heaven", "Always Coming Home"];

const comparisons = {
  gallery: {
    leak: ["Interactive circular gallery", "GSAP-powered experience. Drag to interact."],
    note: "Captions identify the places. Neighboring controls make browsing discoverable.",
    render: renderGallery,
  },
  dashboard: {
    leak: ["Premium bento dashboard", "Responsive cards optimized for real-time analytics."],
    note: "The date range, totals, and chart communicate the data.",
    render: renderDashboard,
  },
  editor: {
    leak: ["Advanced editing experience", "Image cropping functionality is enabled."],
    note: "The crop control and preview show the available operation.",
    render: renderEditor,
  },
  landing: {
    leak: ["Modern, premium, interactive interface", "Built with responsive sections and smooth hover effects."],
    note: "The benefit and sample report help a prospective customer understand the product.",
    render: renderLanding,
  },
  portfolio: {
    leak: ["Selected Interactive Work", "A modern portfolio with rich interactive transitions."],
    note: "Project titles, descriptions, and credits are deliberate editorial content.",
    render: renderPortfolio,
  },
  search: {
    leak: ["Search experience enabled", "Smart live filtering responds as you type."],
    note: "The search field, matching titles, and empty result message serve the task.",
    render: renderSearch,
  },
};

function renderExample() {
  const selected = comparisons[example.value];
  const before = document.querySelector('input[name="comparison"]:checked').value === "before";
  demo.replaceChildren();
  if (before) {
    const banner = document.createElement("div");
    const title = document.createElement("strong");
    banner.className = "leakage";
    title.textContent = selected.leak[0];
    banner.append(title, selected.leak[1]);
    demo.append(banner);
  }
  const content = document.createElement("div");
  demo.append(content);
  selected.render(content);
  comparisonNote.textContent = selected.note;
}

function renderGallery(container) {
  container.innerHTML = `
    <h3>Field trails</h3>
    <div class="demo-gallery" role="group" aria-label="Trail gallery" tabindex="0">
      <figure>
        <img width="600" height="275" draggable="false" alt="">
        <figcaption aria-live="polite"></figcaption>
      </figure>
    </div>
    <div class="demo-actions">
      <button type="button" data-step="-1">Previous</button>
      <button type="button" data-step="1">Next</button>
      <span class="gallery-position"></span>
    </div>`;
  const track = container.querySelector(".demo-gallery");
  const image = track.querySelector("img");
  const caption = track.querySelector("figcaption");
  const position = container.querySelector(".gallery-position");
  let gesture = null;

  function show(step) {
    exampleState.gallery = (exampleState.gallery + step + scenes.length) % scenes.length;
    const scene = scenes[exampleState.gallery];
    image.src = `./assets/${scene.file}.png`;
    image.alt = `Illustrated landscape for ${scene.name}`;
    const region = document.createElement("span");
    region.textContent = scene.region;
    caption.replaceChildren(scene.name, region);
    position.textContent = `${exampleState.gallery + 1} of ${scenes.length}`;
  }

  for (const button of container.querySelectorAll("[data-step]")) {
    button.addEventListener("click", () => show(Number(button.dataset.step)));
  }
  track.addEventListener("keydown", (event) => {
    if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
    event.preventDefault();
    show(event.key === "ArrowRight" ? 1 : -1);
  });
  track.addEventListener("pointerdown", (event) => {
    if (!event.isPrimary || event.button !== 0) return;
    gesture = { id: event.pointerId, x: event.clientX, y: event.clientY, active: false };
  });
  track.addEventListener("pointermove", (event) => {
    if (gesture?.id !== event.pointerId || gesture.active) return;
    const dx = Math.abs(event.clientX - gesture.x);
    const dy = Math.abs(event.clientY - gesture.y);
    if (dy > 12 && dy > dx) {
      gesture = null;
    } else if (dx > 14 && dx > dy) {
      gesture.active = true;
      track.setPointerCapture(event.pointerId);
    }
  });
  track.addEventListener("pointerup", (event) => {
    if (gesture?.id !== event.pointerId) return;
    const dx = event.clientX - gesture.x;
    if (gesture.active && Math.abs(dx) > 35) show(dx < 0 ? 1 : -1);
    gesture = null;
  });
  track.addEventListener("pointercancel", () => { gesture = null; });
  show(0);
}

function renderDashboard(container) {
  container.innerHTML = `
    <h3>Visit summary</h3>
    <div class="demo-actions">
      <label for="visit-period">Date range</label>
      <select id="visit-period"><option value="week">Last 7 days</option><option value="month">Last 30 days</option></select>
      <span>Sample data</span>
    </div>
    <p class="visit-total" role="status"></p>
    <div class="chart" aria-hidden="true"></div>`;
  const period = container.querySelector("select");
  const totals = container.querySelector(".visit-total");
  const chart = container.querySelector(".chart");
  const series = { week: [51, 74, 45, 63, 81, 39, 64], month: [211, 291, 266, 321, 305, 382, 131] };
  period.value = exampleState.dashboard;

  function show() {
    exampleState.dashboard = period.value;
    const values = series[period.value];
    const visits = values.reduce((total, value) => total + value, 0);
    totals.textContent = `${visits.toLocaleString("en")} visits`;
    chart.replaceChildren(...values.map((value) => {
      const bar = document.createElement("span");
      bar.className = "bar";
      bar.style.height = `${5 * value / Math.max(...values)}rem`;
      return bar;
    }));
  }

  period.addEventListener("change", show);
  show();
}

function renderEditor(container) {
  container.innerHTML = `
    <h3>Crop preview</h3>
    <div class="demo-actions">
      <label for="crop-ratio">Aspect ratio</label>
      <select id="crop-ratio"><option value="square">1:1 Square</option><option value="wide">16:9 Wide</option><option value="portrait">4:5 Portrait</option></select>
    </div>
    <img class="editor-image" src="./assets/juniper.png" alt="Cropped illustration of Juniper Pass" width="275" height="275">`;
  const ratio = container.querySelector("select");
  const image = container.querySelector("img");
  ratio.value = exampleState.editor;

  function applyRatio() {
    exampleState.editor = ratio.value;
    image.dataset.ratio = ratio.value;
  }

  ratio.addEventListener("change", applyRatio);
  applyRatio();
}

function renderLanding(container) {
  container.innerHTML = `
    <h3>Share weekly reports with your team</h3>
    <p class="helper">See what changed and give the next owner a place to start.</p>
    <div class="demo-actions"><button type="button" aria-expanded="false" aria-controls="sample-report">View sample report</button></div>
    <div class="example-detail" id="sample-report" hidden>
      <p><strong>Sample report · Week 18</strong></p>
      <p>Three customer interviews completed. Next owner: Research. Review the interview notes before Thursday.</p>
    </div>`;
  const button = container.querySelector("button");
  const report = container.querySelector("#sample-report");
  function update() {
    button.setAttribute("aria-expanded", String(exampleState.landing));
    button.textContent = exampleState.landing ? "Hide sample report" : "View sample report";
    report.hidden = !exampleState.landing;
  }
  button.addEventListener("click", () => {
    exampleState.landing = !exampleState.landing;
    update();
  });
  update();
}

function renderPortfolio(container) {
  container.innerHTML = `
    <h3>Selected work</h3>
    <div class="demo-actions" role="group" aria-label="Projects"></div>
    <div class="example-detail" role="status"></div>`;
  const choices = container.querySelector(".demo-actions");
  const detail = container.querySelector(".example-detail");
  const buttons = projects.map((project, index) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = project.name;
    button.addEventListener("click", () => show(index));
    return button;
  });
  choices.append(...buttons);

  function show(index) {
    exampleState.portfolio = index;
    const project = projects[index];
    const credit = document.createElement("p");
    credit.className = "helper";
    credit.textContent = project.credit;
    const summary = document.createElement("p");
    summary.textContent = project.detail;
    detail.replaceChildren(summary, credit);
    buttons.forEach((button, buttonIndex) => button.setAttribute("aria-pressed", String(buttonIndex === index)));
  }
  show(exampleState.portfolio);
}

function renderSearch(container) {
  container.innerHTML = `
    <h3>Library catalog</h3>
    <div class="demo-actions">
      <label for="query">Search books</label>
      <input type="search" class="query" id="query" aria-controls="results">
      <button type="button">Clear</button>
    </div>
    <p class="helper" role="status"></p>
    <ul class="search-results" id="results"></ul>`;
  const input = container.querySelector("input");
  const status = container.querySelector('[role="status"]');
  const results = container.querySelector("ul");
  input.value = exampleState.search;
  function filter() {
    exampleState.search = input.value;
    const query = input.value.trim().toLowerCase();
    const matches = books.filter((book) => book.toLowerCase().includes(query));
    status.textContent = matches.length ? `${matches.length} ${matches.length === 1 ? "result" : "results"}` : "No matching books. Try a different title.";
    results.replaceChildren(...matches.map((book) => {
      const item = document.createElement("li");
      item.textContent = book;
      return item;
    }));
  }
  input.addEventListener("input", filter);
  container.querySelector("button").addEventListener("click", () => {
    input.value = "";
    filter();
    input.focus();
  });
  filter();
}

example.addEventListener("change", renderExample);
for (const toggle of document.querySelectorAll('input[name="comparison"]')) {
  toggle.addEventListener("change", renderExample);
}
renderExample();

const scenarios = [
  ["Travel gallery", "Visitors are choosing a destination in a familiar photo gallery with visible arrows.", "GSAP-powered gallery", "Remove", "The library name does not guide destination browsing. Preserve the arrow controls, captions, and any necessary pause control."],
  ["3D product viewer", "Shoppers are seeing a custom furniture viewer for the first time.", "Drag to rotate. You can also use the arrow keys.", "Keep", "The gesture and its keyboard equivalent are hard to infer here. Keep the short hint within reach of the viewer."],
  ["First upload", "A document uploader accepts PDF files under 10 MB and supports pasting.", "Upload your files here", "Refine", "Name the supported type, limit, and useful alternative. Try “Drop or paste a PDF up to 10 MB, or browse.”"],
  ["Learning CSS", "A tutorial shows how a dashboard layout adapts with CSS Grid.", "Responsive CSS Grid layout", "Keep", "The technique is the subject of the lesson. The heading identifies what the reader is learning."],
  ["Checkout", "A customer needs to review the fees before confirming payment.", "Estimated tax and delivery", "Keep", "A buying decision depends on these costs. Keep the breakdown readable near the total."],
  ["Existing registration form", "The page already has a visible submit button labeled Create account.", "Click the button below to create your account", "Remove", "The sentence repeats a clear button label. Preserve eligibility and account requirements that users still need."],
  ["Failed export", "A local editing tool cannot save to the chosen location.", "Export failed", "Refine", "Add a recovery action when known. “Choose a writable folder and try again” gives the user a concrete next step."],
  ["Trust claim", "A new service has no customer metrics ready to publish.", "Trusted by 10,000 teams", "Remove", "There is no evidence for the count. Explain the actual service instead."],
  ["Editorial sequence", "The photographer provided numbered chapters for a deliberate exhibition sequence.", "01, 02, 03 alongside chapter titles", "Keep", "The numbering is intentional, authored wayfinding. Keep it with the titles."],
  ["Account deletion", "A dialog asks for confirmation before permanent deletion.", "Your profile and saved items will be deleted", "Keep", "The consequence is necessary for an informed decision. Keep the cancel action and specific destructive control."],
];
const scenario = document.querySelector("#scenario");
const questionContext = document.querySelector("#question-context");
const proposal = document.querySelector("#proposal");
const answer = document.querySelector("#answer");
const choices = [...document.querySelectorAll("[data-choice]")];

scenarios.forEach(([label], index) => scenario.add(new Option(label, String(index))));

function showScenario() {
  const [, context, candidate] = scenarios[Number(scenario.value)];
  questionContext.textContent = context;
  proposal.textContent = `“${candidate}”`;
  answer.textContent = "Choose what you would do with the proposed element.";
  choices.forEach((button) => button.setAttribute("aria-pressed", "false"));
}

scenario.addEventListener("change", showScenario);
for (const button of choices) {
  button.addEventListener("click", () => {
    const [, , , suggested, explanation] = scenarios[Number(scenario.value)];
    choices.forEach((choice) => choice.setAttribute("aria-pressed", String(choice === button)));
    const heading = document.createElement("strong");
    heading.textContent = `Recommended: ${suggested}`;
    answer.replaceChildren(heading, explanation);
  });
}
showScenario();
