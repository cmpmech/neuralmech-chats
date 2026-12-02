// The chats: outline of the book sections with content on the left, one example at a time on the right,
// its sets (evaluations, training data, ...) behind a switch and each set paged with <- / -> and the arrow keys.
// <body data-panes="2"> shows all sets of an example side by side on wide screens instead of the switch.
const EX = window.CHATS.examples;
const byId = Object.fromEntries(EX.map(e => [e.id, e]));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, "-");
const store = (k, v) => { try { return v === undefined ? localStorage.getItem(k) : localStorage.setItem(k, v); } catch (e) { return null; } };
const root = document.documentElement;
const narrow = matchMedia("(max-width: 900px)");
const wide = matchMedia("(min-width: 1300px)");

// ------------------------------------- top bar ----------------------------------------
document.body.insertAdjacentHTML("afterbegin", `<header class="top">
  <button id="navbtn" class="icon" aria-label="Show or hide the contents" aria-controls="outline">&#9776;</button>
  <a class="brand" href="../">Deep Learning in Computational Mechanics<span>An Honest Reference</span></a>
  <span class="grow"></span>
  <nav class="steps" aria-label="Previous and next example"></nav>
  <a class="gh" href="https://github.com/cmpmech/neuralmech-chats" target="_blank" rel="noopener">GitHub</a>
  <button id="themebtn" class="icon" aria-label="Switch between light and dark">&#9680;</button>
</header><div class="frame"><nav id="outline"></nav><main id="main"></main></div>`);

document.getElementById("themebtn").onclick = () => {
  const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  store("theme", root.dataset.theme);
};
const setNav = open => { document.body.classList.toggle("nav-closed", !open); document.getElementById("navbtn").setAttribute("aria-expanded", open); };
setNav(narrow.matches ? false : store("nav") !== "closed");
document.getElementById("navbtn").onclick = () => {
  const open = document.body.classList.contains("nav-closed");
  setNav(open);
  if (!narrow.matches) store("nav", open ? "open" : "closed");
};

// ------------------------------------- outline ----------------------------------------
// only the chapters and sections that have an example; the example carries the number of its subsection
let html = "", chapter = "", section = "";
for (const e of EX) {
  const [ch, sec, sub] = e.path;
  if (ch[0] !== chapter) { html += `<div class="ch"><span>Chapter ${ch[0]}</span>${esc(ch[1])}</div>`; chapter = ch[0]; section = ""; }
  if (sec && sec[0] !== section) { html += `<div class="sec"><span class="n">${sec[0]}</span>${esc(sec[1])}</div>`; section = sec[0]; }
  if (!sec) section = "";
  html += `<a class="ex" href="#${e.id}" data-id="${e.id}"><span class="n">${(sub || sec || ch)[0]}</span>${esc(e.title)}</a>`;
}
document.getElementById("outline").innerHTML = html + `<a class="legal" href="../legal.html">Legal notice and privacy</a>`;

// -------------------------------------- bubbles ---------------------------------------
const fmt = t => String(t).split(/```[\w+-]*\n?/).map((p, i) => i % 2 ? `<pre class="code">${esc(p.replace(/\n$/, ""))}</pre>` : esc(p)).join("");
const lab = (l, n) => l || n ? `<div class="lab"><b>${esc(l || "")}</b><span>${esc(n || "")}</span></div>` : "";
const body = t => (t.think ? `<div class="think">${fmt(t.think)}</div>` : "") + `<div class="text">${fmt(t.text || "(empty answer)")}</div>`;
function turn(t) {
  if (t.role === "row") return `<div class="row" style="--n:${t.cells.length}">${t.cells.map(c => `<div class="cell">${lab(c.label, c.note)}<div class="bubble model">${body(c)}</div></div>`).join("")}</div>`;
  if (t.role === "model") return `<div class="msg model">${lab(t.label, t.note)}<div class="bubble model">${body(t)}</div></div>`;
  const img = t.image ? `<img src="${esc(t.image)}" alt="Image given to the model">` : "";
  return `<div class="msg user">${t.label ? lab(t.label) : ""}<div class="bubble user${t.role === "context" ? " ctx" : ""}">${img}${fmt(t.text)}</div></div>`;
}
const itemHTML = it => it.turns.map(turn).join("") + (it.source ? `<div class="source">${esc(it.source)}</div>` : "");

// ------------------------------------- browsers ---------------------------------------
const pos = {};           // pos[id][set] = item index
let current = null, active = 0;

function pane(e, s, showName) {
  const set = e.sets[s], n = set.items.length, i = pos[e.id][s];
  let opts = "", group = null;
  set.items.forEach((it, k) => {
    if (it.group !== group) { opts += (group ? "</optgroup>" : "") + (it.group ? `<optgroup label="${esc(it.group)}">` : ""); group = it.group; }
    const l = it.label || `${k + 1}`;
    opts += `<option value="${k}"${k === i ? " selected" : ""}>${k + 1}. ${esc(l.length > 90 ? l.slice(0, 88) + "…" : l)}</option>`;
  });
  const nav = n > 1 ? `<div class="pager">
      <button class="prev" aria-label="Previous"${i === 0 ? " disabled" : ""}>&larr;</button>
      <span class="count">${(i + 1).toLocaleString("en")} / ${n.toLocaleString("en")}</span>
      <button class="next" aria-label="Next"${i === n - 1 ? " disabled" : ""}>&rarr;</button>
      <select aria-label="Jump to">${opts}${group ? "</optgroup>" : ""}</select></div>` : "";
  return `<section class="pane${s === active ? " active" : ""}" data-set="${s}">${showName ? `<h2>${esc(set.name)}</h2>` : ""}${nav}<div class="item">${itemHTML(set.items[i])}</div></section>`;
}

function render() {
  const e = current, panes = document.body.dataset.panes === "2" && wide.matches && e.sets.length > 1;
  const [ch, sec, sub] = e.path, num = (sub || sec || ch)[0];
  const switcher = !panes && e.sets.length > 1 ? `<div class="switch" role="tablist">${e.sets.map((s, k) =>
    `<button role="tab" data-k="${k}" aria-selected="${k === active}">${esc(s.name)} <span>${s.items.length.toLocaleString("en")}</span></button>`).join("")}</div>` : "";
  const links = (name, ls) => ls.length ? `<div><span>${name}</span>${ls.map(l => `<a href="${l.url}" target="_blank" rel="noopener">${esc(l.name)}</a>`).join("")}</div>` : "";
  document.getElementById("main").innerHTML = `<h1><span class="n">${num}</span>${esc(e.title)}</h1>${switcher}
    <div class="panes${panes ? " two" : ""}">${panes ? e.sets.map((_, k) => pane(e, k, true)).join("") : pane(e, active, false)}</div>
    <div class="links">${links("Code", e.code)}${links("Data", e.data)}</div>`;
  document.querySelectorAll("#outline a.ex").forEach(a => a.classList.toggle("on", a.dataset.id === e.id));
  const k = EX.indexOf(e), step = (x, cls) => x ? `<a class="${cls}" href="#${x.id}"><span class="n">${(x.path[2] || x.path[1] || x.path[0])[0]}</span> <span class="t">${esc(x.title)}</span></a>` : "";
  document.querySelector(".top .steps").innerHTML = step(EX[k - 1], "prev") + step(EX[k + 1], "next");
}

function writeHash() {
  const s = current.sets[active];
  history.replaceState(null, "", `#${current.id}` + (current.sets.length > 1 || s.items.length > 1 ? `/${slug(s.name)}/${pos[current.id][active] + 1}` : ""));
}

function go(s, i) {           // show item i of set s
  const n = current.sets[s].items.length;
  pos[current.id][s] = Math.max(0, Math.min(n - 1, i));
  active = s;
  render();
  const p = document.querySelector(`.pane[data-set="${s}"]`);
  if (p.getBoundingClientRect().top < 48) p.scrollIntoView();
  writeHash();
}

function route() {
  const [id, set, num] = decodeURIComponent(location.hash.slice(1)).split("/");
  current = byId[id] || EX[0];
  pos[current.id] = pos[current.id] || current.sets.map(() => 0);
  const k = current.sets.findIndex(s => slug(s.name) === set);
  active = k < 0 ? 0 : k;
  if (num) pos[current.id][active] = Math.max(0, Math.min(current.sets[active].items.length - 1, +num - 1 || 0));
  render();
  if (narrow.matches) setNav(false);
  scrollTo(0, 0);
}

document.getElementById("main").addEventListener("click", ev => {
  const tab = ev.target.closest(".switch button");
  if (tab) return go(+tab.dataset.k, pos[current.id][+tab.dataset.k]);
  const p = ev.target.closest(".pane");
  if (!p) return;
  active = +p.dataset.set;
  document.querySelectorAll(".pane").forEach(x => x.classList.toggle("active", x === p));
  if (ev.target.closest(".prev")) go(active, pos[current.id][active] - 1);
  if (ev.target.closest(".next")) go(active, pos[current.id][active] + 1);
});
document.getElementById("main").addEventListener("change", ev => {
  if (ev.target.matches(".pager select")) go(+ev.target.closest(".pane").dataset.set, +ev.target.value);
});
addEventListener("keydown", ev => {
  if (ev.altKey || ev.ctrlKey || ev.metaKey || ev.target.closest("input, select, textarea")) return;
  const d = { ArrowLeft: -1, ArrowRight: 1 }[ev.key];
  if (d && current.sets[active].items.length > 1) { ev.preventDefault(); go(active, pos[current.id][active] + d); }
});
addEventListener("hashchange", route);
wide.addEventListener("change", render);
route();
