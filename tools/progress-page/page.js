// Фильтр живёт в адресе (?show=core), неделя и серия считаются на сегодня.
const filter = document.getElementById("filter");
const apply = (show) => {
  let shown = 0;
  for (const body of document.querySelectorAll("tbody")) {
    let inStage = 0;
    for (const row of body.querySelectorAll("tr[data-tags]")) {
      row.hidden = show !== "all" && !row.dataset.tags.split(" ").includes(show);
      if (!row.hidden) inStage++;
    }
    body.hidden = !inStage;
    shown += inStage;
  }
  document.querySelector(".ledger table").hidden = !shown;
  document.getElementById("empty").hidden = shown > 0;
};
filter.hidden = false;
const wanted = filter.querySelector(`[value="${CSS.escape(new URLSearchParams(location.search).get("show") || "all")}"]`);
if (wanted) { wanted.checked = true; apply(wanted.value); }
filter.addEventListener("change", ({ target }) => {
  apply(target.value);
  const url = new URL(location.href);
  if (target.value === "all") url.searchParams.delete("show"); else url.searchParams.set("show", target.value);
  try { history.replaceState(null, "", url); } catch { /* file:// в некоторых браузерах */ }
});

const stats = document.querySelector(".stats");
const goal = Number(stats.dataset.goal);
const key = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
const now = new Date();
const today = key(now);
const dates = stats.dataset.dates.split(" ").filter((d) => d && d <= today);
const monday = new Date(now.getFullYear(), now.getMonth(), now.getDate() - ((now.getDay() + 6) % 7));
stats.querySelector("[data-week]").textContent = `${dates.filter((d) => d >= key(monday)).length} из ${goal}`;

// Те же правила, что в streak() виджета: за неделю можно пропустить 7 - goal дней.
let count = 0, missed = 0;
if (dates.length) {
  const [y, m, d] = dates[0].split("-").map(Number);
  for (const day = new Date(y, m - 1, d); key(day) <= today; day.setDate(day.getDate() + 1)) {
    if (day.getDay() === 1) missed = 0;
    if (dates.includes(key(day))) count++;
    else if (count && key(day) !== today && ++missed > 7 - goal) count = missed = 0;
  }
}
const word = { one: "день", few: "дня", many: "дней", other: "дня" }[new Intl.PluralRules("ru").select(count)];
stats.querySelector("[data-streak]").textContent = `${count} ${word}`;
