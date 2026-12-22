function initPlanner(config) {
const courses = config.courses.map((course) => [...course]);
const optatives = config.optatives.map(([name, hours, code, prerequisites = [], credits]) => ({
  id: `opt-${code}`, name, hours, code, prerequisites, credits, free: false,
}));
const optativeById = new Map(optatives.map((item) => [item.id, item]));
const planKey = config.storagePrefix + "PlanV1";
let storageUnavailable = false;
function storageRead(key) {
  try { return localStorage.getItem(key); }
  catch { storageUnavailable = true; return null; }
}
function readJSON(raw, fallback) {
  try { return raw === null ? fallback : JSON.parse(raw); }
  catch { return fallback; }
}
const objectOrEmpty = (value) => value && typeof value === "object" && !Array.isArray(value) ? value : {};
const arrayOrEmpty = (value) => Array.isArray(value) ? value : [];
const validStoredId = (id) => typeof id === "string" && /^[a-zA-Z0-9_-]{1,100}$/.test(id);
const storageMessage = (message) => { document.querySelector("#storage-status").textContent = message; };
const escapeHTML = (value) => String(value).replace(/[&<>"']/g, (ch) => ({
  "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;",
})[ch]);
const titleConnectors = new Set("a à às ao aos as com da das de do dos e em entre na nas no nos o os ou para pela pelas pelo pelos por sem sob sobre".split(" "));
function displayCourseName(value) {
  let first = true;
  const title = String(value).replace(/\p{L}[\p{L}\p{M}]*/gu, (word) => {
    const lower = word.toLocaleLowerCase("pt-BR");
    const keepLower = !first && titleConnectors.has(lower);
    first = false;
    if (keepLower) return lower;
    if (lower === "ead") return "EaD";
    if (/^(?:i{1,3}|iv|v|vi{1,3}|ix|x|xi{1,3}|xiv|xv)$/i.test(word)) return word.toUpperCase();
    if (word.length > 1 && word === word.toLocaleUpperCase("pt-BR")) return word;
    return lower.charAt(0).toLocaleUpperCase("pt-BR") + lower.slice(1);
  });
  return escapeHTML(title);
}
function continuousOrder(course) {
  if (config.continuousOrder) {
    const rank = config.continuousOrder.indexOf(course[0]);
    return rank < 0 ? config.continuousOrder.length : rank;
  }
  const name = normalizeSearch(course[2]).trim();
  if (name.startsWith("atividades complementares")) return 0;
  if (name.startsWith("unidade curricular especial de extensao")) return 1;
  return 2;
}
function optativeCourse(item) {
  return [item.id, item.code ?? "", item.name, item.semester,
    item.credits ?? 0, item.hours, item.prerequisites ?? []];
}
const initialSemesters = config.initialSemesters ?? 10;
const officialMaximumSemesters = config.officialMaximumSemesters ?? 15;
const baseCourseIds = new Set(courses.map((c) => c[0]));
const completionPaths = config.completionPaths ?? [];
const completionPathIds = new Set(completionPaths.flatMap((path) => path.ids));
const notAlternative = (c) => !completionPathIds.has(c[0]);
function bestCompletionPath(rows, value) {
  if (!completionPaths.length) return 0;
  const byPathId = new Map(rows.filter((c) => completionPathIds.has(c[0])).map((c) => [c[0], value(c)]));
  return Math.max(...completionPaths.map(({ ids }) =>
    ids.reduce((sum, id) => sum + (byPathId.get(id) ?? 0), 0),
  ));
}
const defaultSemesters = Object.fromEntries(courses.map((c) => [c[0], c[3]]));
const defaultSemesterOrder = courses
  .filter((c) => c[3] !== "continuous")
  .reduce((result, c) => (result[c[3]] ??= []).push(c[0]) && result, {});
let selectedOptatives, byId, done, continuousHours, semesterCount, semesterOrder, enrolled;
let currentRaw = storageRead(planKey);
let previewFadeIds = new Set();
let pendingPrereqIds = new Set();
let draggedCourseId = null,
  touchDragTimer = null,
  touchDragStarted = false,
  touchStartPoint = null,
  touchDragSource = null,
  touchDragPoint = null,
  touchAutoScrollDirection = 0,
  touchAutoScrollTimer = null,
  ignoreCourseClickUntil = 0;
function loadPlan(raw) {
  const legacy = (key, fallback) => readJSON(storageRead(config.storagePrefix + key), fallback);
  const data = raw === null ? {
    done: legacy("Done", []), hours: legacy("ContinuousHours", {}),
    optatives: legacy("SelectedOptatives", []), layout: legacy("SemesterLayout", {}),
    order: legacy("SemesterOrder", {}), count: legacy("SemesterCount", initialSemesters),
  } : objectOrEmpty(readJSON(raw, {}));
  courses.splice(0, courses.length, ...courses.filter((c) => baseCourseIds.has(c[0])));
  const validSemester = (value) => Number.isInteger(value) && value >= 1 && value <= 18;
  const ids = new Set(baseCourseIds);
  const layout = objectOrEmpty(data.layout);
  const idMap = new Map();
  const savedId = (id) => idMap.get(id) ?? id;
  selectedOptatives = arrayOrEmpty(data.optatives).filter((item) => {
    if (!item || typeof item.id !== "string" || !validStoredId(item.id) || ids.has(item.id)
        || typeof item.name !== "string" || !Number.isFinite(item.hours) || item.hours < 1) return false;
    ids.add(item.id);
    return true;
  }).map((item) => {
    if (item.free) return { ...item, prerequisites: [] };
    const id = config.legacyOptatives?.[item.id] ?? item.id,
      official = optativeById.get(id);
    if (!official || (ids.has(id) && id !== item.id))
      return { ...item, free: false, historical: true, prerequisites: [] };
    if (id !== item.id) {
      idMap.set(item.id, id);
      ids.add(id);
      if (layout[item.id] !== undefined && layout[id] === undefined) layout[id] = layout[item.id];
    }
    return { ...item, ...official, historical: false };
  });
  selectedOptatives.forEach((item) => courses.push(optativeCourse(item)));
  byId = Object.fromEntries(courses.map((c) => [c[0], c]));
  courses.forEach((c) => {
    if (defaultSemesters[c[0]] === "continuous") { c[3] = "continuous"; return; }
    const storedSemester = validSemester(layout[c[0]]) ? layout[c[0]]
      : validSemester(defaultSemesters[c[0]]) ? defaultSemesters[c[0]]
      : validSemester(c[3]) ? c[3] : 1;
    c[3] = Math.max(electiveSemesterMinimum(c[0]), storedSemester);
  });
  semesterCount = Math.max(validSemester(Number(data.count)) ? Number(data.count) : initialSemesters,
    initialSemesters, ...courses.map((c) => c[3] === "continuous" ? 0 : c[3]));
  semesterOrder = Object.fromEntries(Object.entries(objectOrEmpty(data.order))
    .map(([term, order]) => [term, arrayOrEmpty(order).map(savedId)]));
  done = new Set(arrayOrEmpty(data.done).map(savedId).filter((id) => ids.has(id)));
  enrolled = new Set(arrayOrEmpty(data.enrolled).filter(
    (id) => Object.values(config.enrolmentAlternatives ?? {}).includes(id),
  ));
  continuousHours = Object.fromEntries(courses.filter((c) => c[3] === "continuous").map((c) => [
    c[0], automaticExtension(c[0]) ? 0 : Math.min(c[5], Math.max(0, Number(objectOrEmpty(data.hours)[c[0]]) || 0)),
  ]));
}
loadPlan(currentRaw);
const termName = (t) => `${t}º semestre`;
const prerequisiteGroups = (c) => c[6].map((group) => Array.isArray(group) ? group : [group]);
const needsCourse = (course, id) => prerequisiteGroups(course).some((group) => group.includes(id));
function prerequisiteMet(course, id, path, qualifiedThresholds, memo) {
  return (config.enrolmentAlternatives?.[course[0]] === id && enrolled.has(id))
    || validCompletion(id, path, qualifiedThresholds, memo);
}
function automaticExtension(id) {
  const extension = config.electiveExtension;
  return !!extension?.automatic && extension.continuousId === id;
}
function electiveExtensionHours(item) {
  if (!config.electiveExtension || item.free || item.historical) return 0;
  if (config.electiveExtension.ids && !config.electiveExtension.ids.includes(item.id)) return 0;
  return config.hoursById[item.id]?.[2] ?? 0;
}
function combinedExtension(id) {
  return !!config.electiveExtension?.combined && config.electiveExtension.continuousId === id;
}
function extensionCatalogId(id) {
  const extension = config.electiveExtension;
  return (extension?.automatic || extension?.combined) && extension.ids?.includes(id);
}
function continuousProgress(id, path = new Set(), qualifiedThresholds) {
  const manual = continuousHours[id] || 0;
  if (!automaticExtension(id) && !combinedExtension(id)) return manual;
  const nextPath = new Set([...path, id]);
  const fromOptatives = selectedOptatives.reduce((total, item) => {
    const hours = electiveExtensionHours(item);
    return total + (hours && validCompletion(item.id, nextPath, qualifiedThresholds) ? hours : 0);
  }, 0);
  return Math.min(byId[id][5], manual + Math.min(config.electiveExtension.maximum, fromOptatives));
}
// Cache only within one walk of a verified acyclic graph, never across edits.
function validCompletion(id, path = new Set(), qualifiedThresholds, memo = config.memoizePrerequisites ? new Map() : null) {
  if (!byId[id] || path.has(id)) return false;
  if (byId[id][3] === "continuous") return continuousProgress(id, path, qualifiedThresholds) >= byId[id][5];
  if (!done.has(id)) return false;
  if (memo?.has(id)) return memo.get(id);
  const course = byId[id], nextPath = new Set([...path, id]);
  if (config.minimumBefore?.[id]
      && (qualifiedThresholds ? !qualifiedThresholds.has(id) : academicHoursMissing(course))) return false;
  const valid = prerequisiteGroups(course).every((group) =>
    group.some((req) => prerequisiteMet(course, req, nextPath, qualifiedThresholds, memo)));
  memo?.set(id, valid);
  return valid;
}
// A manually approved allocation may split hours between groups, but never duplicate them.
function manualElectiveGroupsFor(item) {
  if (!config.manualElectiveGroups || config.electiveGroups?.some((group) => group.ids.includes(item.id))) return [];
  return config.electiveGroups ?? [];
}
function manualElectiveAllocation(item, hours = item.hours) {
  const choices = manualElectiveGroupsFor(item).map(({ id }) => [id, item.groupHours?.[id] ?? 0]);
  if (choices.some(([, n]) => !Number.isInteger(n) || n < 0)
      || choices.reduce((sum, [, n]) => sum + n, 0) > hours) return {};
  return Object.fromEntries(choices);
}
// Some curricula require one variant per rotation area and limit the recess variants.
function variantConflict(group, id, selectedIds) {
  if (!group?.variantAreas) return "";
  const area = group.variantAreas.find((ids) => ids.includes(id));
  if (!area) return "";
  if (area.some((variant) => selectedIds.has(variant))) {
    return "Já há uma opção desta área na grade. Remova a anterior para trocar.";
  }
  if (group.reducedLimit == null) return "";
  const reduced = area[1] === id;
  const used = group.variantAreas.filter((ids) => selectedIds.has(ids[reduced ? 1 : 0])).length;
  const limit = reduced ? group.reducedLimit : group.variantAreas.length - group.reducedLimit;
  return used >= limit ? (reduced ? "Os dois recessos já foram planejados." : "O limite de rodízios sem recesso já foi atingido. Planeje os dois recessos nas demais áreas.")
    : "";
}
function electiveGroupOf(id) {
  return config.electiveGroups?.find((group) => group.ids.includes(id));
}
function electiveSemesterMinimum(id) {
  return electiveGroupOf(id)?.earliestSemester ?? 1;
}
// Named buckets are disjoint. Extra hours in one do not substitute for another.
function electiveCredits(items, separateExtension = false) {
  const groups = (config.electiveGroups ?? []).map((group) => ({ ...group, completed: 0, selectedIds: new Set() }));
  let listed = 0, free = 0;
  for (const item of items) {
    if (item.historical) continue;
    if (item.free) {
      if (config.manualElectiveGroups) {
        const available = Math.max(0, Math.min(item.hours, config.freeHours - free));
        const allocation = manualElectiveAllocation(item);
        let allocated = 0;
        for (const group of groups) {
          const share = Math.min(allocation[group.id] ?? 0, available - allocated);
          group.completed += share;
          allocated += share;
        }
      }
      free += item.hours;
      continue;
    }
    const hasUnclassifiedExtension = config.electiveExtension?.pendingIds?.includes(item.id);
    const extension = hasUnclassifiedExtension ? config.hoursById[item.id]?.[2] ?? 0 : electiveExtensionHours(item);
    const hours = item.hours - (separateExtension ? extension : 0);
    const group = groups.find((entry) => entry.ids.includes(item.id));
    if (group) {
      if (!variantConflict(group, item.id, group.selectedIds)) {
        group.completed += hours;
        group.selectedIds.add(item.id);
      }
    }
    else {
      const allocation = manualElectiveAllocation(item, hours);
      let allocated = 0;
      for (const bucket of groups) {
        const share = allocation[bucket.id] ?? 0;
        bucket.completed += share;
        allocated += share;
      }
      listed += hours - allocated;
    }
  }
  const ordinaryMinimum = config.electiveMinimum - groups.reduce((sum, group) => sum + group.minimum, 0);
  const surplus = config.electiveGroupOverflow
    ? groups.reduce((sum, group) => sum + Math.max(0, group.completed - group.minimum), 0)
    : 0;
  const ordinary = listed + Math.min(config.freeHours, free) + surplus;
  return { groups, ordinaryMinimum, ordinary,
    counted: Math.min(ordinaryMinimum, ordinary)
      + groups.reduce((sum, group) => sum + Math.min(group.minimum, group.completed), 0) };
}
function academicHoursBefore(id) {
  const qualifiedThresholds = new Set();
  function count() {
    const valid = courses.filter((course) => validCompletion(course[0], new Set([id]), qualifiedThresholds));
    const requiredHours = valid.filter((c) => baseCourseIds.has(c[0]) && c[3] !== "continuous")
      .reduce((sum, c) => sum + c[5], 0);
    const validIds = new Set(valid.map((c) => c[0]));
    const electives = selectedOptatives.filter((item) => !item.historical && validIds.has(item.id));
    return requiredHours + electiveCredits(electives).counted
      + Object.values(continuousHours).reduce((sum, hours) => sum + hours, 0);
  }
  // Count threshold-gated components only after qualifying without their own hours.
  // A later milestone (such as TCC) cannot count toward an earlier one (estágio).
  const candidates = Object.entries(config.minimumBefore ?? {}).filter(
    ([key]) => key !== id && done.has(key) && defaultSemesters[key] <= defaultSemesters[id],
  );
  let total = count();
  let eligible = candidates.filter(([key, minimum]) => total >= minimum && !qualifiedThresholds.has(key));
  while (eligible.length) {
    for (const [key] of eligible) qualifiedThresholds.add(key);
    total = count();
    eligible = candidates.filter(([key, minimum]) => total >= minimum && !qualifiedThresholds.has(key));
  }
  return total;
}
function academicHoursMissing(course) {
  const minimum = config.minimumBefore?.[course[0]];
  return minimum ? Math.max(0, minimum - academicHoursBefore(course[0])) : 0;
}
function pendingPrereqs(c) {
  return prerequisiteGroups(c)
    .filter((group) => !group.some((id) => prerequisiteMet(c, id)))
    .flat();
}
function electiveRequirementNotice(id) {
  return optativeById.has(id) ? config.electiveNotices?.[id] ?? config.electiveNotice : undefined;
}
function electiveRequirementsUnknown(id) {
  return Boolean(electiveRequirementNotice(id));
}
function isHistorical(id) {
  return selectedOptatives.some((item) => item.id === id && item.historical);
}
function state(c) {
  if (automaticExtension(c[0])) return validCompletion(c[0]) ? "done" : "available";
  if (pendingPrereqs(c).length || academicHoursMissing(c)) return done.has(c[0]) ? "inconsistent" : "locked";
  return done.has(c[0]) ? "done" : "available";
}
function clearDependentPreview() {
  document
    .querySelectorAll(".dependent-preview")
    .forEach((card) =>
      card.classList.remove(
        "dependent-preview",
        "preview-locked",
        "fade-to-blue",
      ),
    );
}
function previewDependents(id) {
  clearDependentPreview();
  courses
    .filter((item) => needsCourse(item, id))
    .forEach((item) => {
      const card = document.querySelector(`[data-course-id="${item[0]}"]`);
      if (!card) return;
      card.classList.add("dependent-preview");
      if (state(item) === "locked") card.classList.add("preview-locked");
      if (previewFadeIds.has(item[0])) card.classList.add("fade-to-blue");
    });
}
function previewPendingPrereqs(course) {
  pendingPrereqIds = new Set(
    course && ["locked", "inconsistent"].includes(state(course))
      ? pendingPrereqs(course)
      : [],
  );
  document.querySelectorAll(".course[data-course-id]").forEach((card) => {
    card.classList.toggle("pending-prereq", pendingPrereqIds.has(card.dataset.courseId));
  });
}
function orderIssue(c) {
  if (c[3] === "continuous") return "";
  if (prerequisiteGroups(c).some((group) => group.every((id) => byId[id]?.[3] >= c[3]))) return "pré-requisito";
  if (config.corequisites?.[c[0]]?.some((id) => byId[id]?.[3] > c[3])) return "correquisito";
  return "";
}
function normalizeSemesterOrder() {
  for (let t = 1; t <= semesterCount; t++) {
    const key = String(t),
      valid = arrayOrEmpty(semesterOrder[key]).filter((id) => byId[id]?.[3] === t),
      missing = courses
        .filter((c) => c[3] === t && !valid.includes(c[0]))
        .map((c) => c[0]);
    semesterOrder[key] = [...valid, ...missing];
  }
}
function refreshFromStorage(raw, message) {
  clearDragState();
  pendingPrereqIds.clear();
  previewFadeIds.clear();
  currentRaw = raw;
  loadPlan(raw);
  resetButtonLabel();
  document.querySelector("#panel").classList.remove("open");
  render();
  storageMessage(message);
}
function planSnapshot() {
  normalizeSemesterOrder();
  selectedOptatives.forEach((item) => { item.semester = byId[item.id]?.[3] ?? item.semester; });
  return {
    done: [...done], hours: continuousHours, optatives: selectedOptatives, enrolled: [...enrolled],
    count: semesterCount, order: semesterOrder,
    layout: Object.fromEntries(courses.filter((c) => c[3] !== "continuous").map((c) => [c[0], c[3]])),
  };
}
function savePlan(change) {
  const commit = () => {
    const latest = storageRead(planKey);
    if (!storageUnavailable && latest !== currentRaw) {
      refreshFromStorage(latest, "Outra aba atualizou a grade. Confira os dados e repita sua alteração.");
      return;
    }
    if (change() === false) return;
    const next = JSON.stringify(planSnapshot());
    try {
      localStorage.setItem(planKey, next);
      currentRaw = next;
      storageUnavailable = false;
      storageMessage("");
    } catch {
      storageMessage("Não foi possível salvar neste navegador. Não feche nem recarregue a página.");
    }
  };
  if (navigator.locks?.request) {
    navigator.locks.request(planKey, commit).catch(() => {
      storageMessage("Não foi possível salvar agora. Tente novamente.");
    });
  } else {
    commit();
  }
}
function placeCourse(course, target, beforeId) {
  Object.values(semesterOrder).forEach((list) => {
    const index = list.indexOf(course[0]);
    if (index >= 0) list.splice(index, 1);
  });
  course[3] = target;
  const list =
      semesterOrder[String(target)] || (semesterOrder[String(target)] = []),
    index = beforeId ? list.indexOf(beforeId) : -1;
  if (index >= 0) list.splice(index, 0, course[0]);
  else list.push(course[0]);
}
function clearDragState() {
  clearTimeout(touchDragTimer);
  clearInterval(touchAutoScrollTimer);
  touchDragTimer = null;
  touchDragStarted = false;
  touchStartPoint = null;
  touchDragPoint = null;
  touchAutoScrollDirection = 0;
  touchAutoScrollTimer = null;
  if (touchDragSource) {
    const { card, placeholder } = touchDragSource;
    placeholder.remove();
    card.classList.remove("touch-moving");
    ["width", "height", "left", "top", "transform"].forEach((property) =>
      card.style.removeProperty(property),
    );
  }
  touchDragSource = null;
  draggedCourseId = null;
  document
    .querySelectorAll(".term,.course")
    .forEach((item) => item.classList.remove("dragging", "drag-over", "drop-before"));
}
function startTouchCard(card) {
  const bounds = card.getBoundingClientRect(),
    styles = getComputedStyle(card),
    placeholder = document.createElement("div");
  placeholder.className = "course-drag-placeholder";
  placeholder.style.height = `${bounds.height}px`;
  placeholder.style.marginBottom = styles.marginBottom;
  card.before(placeholder);
  touchDragSource = { card, placeholder };
  card.classList.add("touch-moving");
  card.style.width = `${bounds.width}px`;
  card.style.height = `${bounds.height}px`;
  card.style.left = `${bounds.left}px`;
  card.style.top = `${bounds.top}px`;
}
function moveTouchCard(touch) {
  if (!touchDragSource || !touchStartPoint) return;
  const x = touch.clientX - touchStartPoint.x,
    y = touch.clientY - touchStartPoint.y;
  touchDragSource.card.style.transform = `translate3d(${x}px, ${y}px, 0)`;
}
function scrollTouchGrid() {
  const grid = document.querySelector("#grid");
  if (!touchDragStarted || !touchAutoScrollDirection || !grid) {
    clearInterval(touchAutoScrollTimer);
    touchAutoScrollTimer = null;
    return;
  }
  const previousPosition = grid.scrollLeft;
  grid.scrollLeft += touchAutoScrollDirection * 14;
  if (grid.scrollLeft === previousPosition) {
    clearInterval(touchAutoScrollTimer);
    touchAutoScrollTimer = null;
    return;
  }
  if (touchDragPoint) touchDropTarget(touchDragPoint);
}
function updateTouchAutoScroll(touch) {
  const edgeSize = Math.min(80, Math.max(48, window.innerWidth * 0.16));
  let direction = 0;
  if (touch.clientX <= edgeSize) direction = -1;
  if (touch.clientX >= window.innerWidth - edgeSize) direction = 1;
  if (direction === touchAutoScrollDirection) return;
  touchAutoScrollDirection = direction;
  clearInterval(touchAutoScrollTimer);
  touchAutoScrollTimer = direction
    ? setInterval(scrollTouchGrid, 16)
    : null;
}
function touchDropTarget(touch) {
  const element = document.elementFromPoint(touch.clientX, touch.clientY),
    course = element?.closest(".course"),
    term = element?.closest(".term");
  document
    .querySelectorAll(".term,.course")
    .forEach((item) => item.classList.remove("drag-over", "drop-before"));
  if (course && course.dataset.courseId !== draggedCourseId) {
    course.classList.add("drop-before");
    return { course, term: course.closest(".term") };
  }
  if (term) {
    term.classList.add("drag-over");
    return { term };
  }
  return null;
}
// SmoothUI Progress (MIT), indicador determinado adaptado ao DOM nativo.
// Ver assets/SmoothUI-LICENSE.txt. A porcentagem da grade já vem do plano.
function updateBar(track, percent, description) {
  track.setAttribute("aria-valuenow", percent);
  track.setAttribute("aria-valuetext", description);
  track.firstElementChild.style.transform = `translateX(${percent - 100}%)`;
}

// Liberada e bloqueada já se distinguem pelo contorno e pelo cadeado; o texto fica para leitores de tela.
function courseTag(status, text, continuous) {
  const icon = { locked: "lock", done: "check" }[status];
  if (continuous || !["disponível", "bloqueada", "concluída"].includes(text)) return `<span class="tag">${text}</span>`;
  const drawing = icon ? `<svg class="icon" aria-hidden="true"><use href="#${icon}-icon"/></svg>` : "";
  return `<span class="tag" title="${text}">${drawing}<span class="sr-only">${text}</span></span>`;
}
function courseButton(c) {
  const continuous = c[3] === "continuous",
    s = state(c),
    issue = orderIssue(c),
    b = document.createElement("button"),
    progress = continuous
      ? `${continuousProgress(c[0])}/${c[5]} h`
      : isHistorical(c[0])
        ? "catálogo anterior"
        : s === "done"
          ? "concluída"
        : s === "locked"
          ? "bloqueada"
          : s === "inconsistent"
            ? "conclusão com pendência"
            : electiveRequirementsUnknown(c[0]) ? "requisitos a conferir" : "disponível";
  b.className =
    "course " +
    s +
    (continuous ? " continuous" : "") +
    (issue ? " invalid-plan" : "") +
    (pendingPrereqIds.has(c[0]) ? " pending-prereq" : "");
  b.dataset.courseId = c[0];
  b.innerHTML = `<span class="name">${displayCourseName(c[2])}</span>${issue ? `<span class="order-warning">⚠ ${issue} fora de ordem</span>` : ""}<span class="meta"><span>${continuous ? "" : `${c[5]} h`}</span>${courseTag(s, progress, continuous)}</span>`;
  if (continuous) {
    const track = document.createElement("span");
    track.className = "bar";
    track.setAttribute("aria-hidden", "true");
    const fill = document.createElement("i");
    const ratio = c[5] ? Math.min(1, continuousProgress(c[0]) / c[5]) : 0;
    fill.style.transform = `translateX(${(ratio - 1) * 100}%)`;
    track.append(fill);
    b.append(track);
  }
  if (!continuous) {
    b.draggable = true;
    b.ondragstart = (e) => {
      draggedCourseId = c[0];
      b.classList.add("dragging");
      e.dataTransfer.effectAllowed = "move";
    };
    b.ondragover = (e) => {
      if (!draggedCourseId || draggedCourseId === c[0]) return;
      e.preventDefault();
      e.stopPropagation();
      b.classList.add("drop-before");
    };
    b.ondragleave = () => b.classList.remove("drop-before");
    b.ondrop = (e) => {
      e.preventDefault();
      e.stopPropagation();
      b.classList.remove("drop-before");
      const course = byId[draggedCourseId];
      if (!course) return;
      savePlan(() => {
        placeCourse(course, c[3], c[0]);
        render();
      });
    };
    b.ondragend = () => {
      clearDragState();
    };
    b.ontouchstart = (e) => {
      if (e.touches.length !== 1) return;
      const touch = e.touches[0];
      touchStartPoint = { x: touch.clientX, y: touch.clientY };
      touchDragTimer = setTimeout(() => {
        draggedCourseId = c[0];
        touchDragStarted = true;
        b.classList.add("dragging");
        startTouchCard(b);
      }, 400);
    };
    b.ontouchmove = (e) => {
      const touch = e.touches[0];
      if (!touch) return;
      if (
        !touchDragStarted &&
        touchStartPoint &&
        Math.hypot(
          touch.clientX - touchStartPoint.x,
          touch.clientY - touchStartPoint.y,
        ) > 10
      ) {
        clearTimeout(touchDragTimer);
        touchDragTimer = null;
      }
      if (!touchDragStarted) return;
      e.preventDefault();
      touchDragPoint = { clientX: touch.clientX, clientY: touch.clientY };
      moveTouchCard(touch);
      touchDropTarget(touch);
      updateTouchAutoScroll(touch);
    };
    b.ontouchend = (e) => {
      clearTimeout(touchDragTimer);
      if (!touchDragStarted) return;
      e.preventDefault();
      const target = touchDropTarget(e.changedTouches[0]),
        course = byId[draggedCourseId];
      ignoreCourseClickUntil = Date.now() + 450;
      if (course && target?.term) {
        const semester = Number(target.term.dataset.semester),
          beforeId = target.course?.dataset.courseId;
        savePlan(() => {
          placeCourse(course, semester, beforeId);
          render();
        });
      }
      clearDragState();
    };
    b.ontouchcancel = clearDragState;
  }
  b.onclick = () => {
    if (Date.now() < ignoreCourseClickUntil) return;
    open(c);
  };
  return b;
}
function render() {
  normalizeSemesterOrder();
  const g = document.querySelector("#grid");
  g.innerHTML = "";
  for (let t = 1; t <= semesterCount; t++) {
    const list = courses
        .filter((c) => c[3] === t)
        .sort(
          (a, b) =>
            semesterOrder[String(t)].indexOf(a[0]) -
            semesterOrder[String(t)].indexOf(b[0]),
        ),
      hours = list.filter(notAlternative).reduce((n, c) => n + (isHistorical(c[0]) ? 0 : c[5]), 0)
        + bestCompletionPath(list, (c) => c[5]);
    const col = document.createElement("section");
    col.className = "term";
    col.dataset.semester = t;
    col.innerHTML = `<div class="term-title"><h2><b>${t}<small>º</small></b> semestre</h2><span>${hours} h</span></div>`;
    if (list.some((c) => completionPathIds.has(c[0]))) {
      col.querySelector(".term-title span").title = "Carga prevista com apenas uma opção de conclusão.";
    }
    col.ondragover = (e) => {
      if (!draggedCourseId) return;
      e.preventDefault();
      col.classList.add("drag-over");
    };
    col.ondragleave = () => col.classList.remove("drag-over");
    col.ondrop = (e) => {
      e.preventDefault();
      col.classList.remove("drag-over");
      const course = byId[draggedCourseId];
      if (!course) return;
      savePlan(() => {
        placeCourse(course, t);
        render();
      });
    };
    list.forEach((c) => col.append(courseButton(c)));
    g.append(col);
  }
  let parallel = document.querySelector("#parallel");
  if (!parallel) {
    parallel = document.createElement("section");
    parallel.id = "parallel";
    parallel.className = "parallel";
    document
      .querySelector("main")
      .insertBefore(parallel, document.querySelector(".foot"));
  }
  parallel.innerHTML = '<h2>Atividades e extensão</h2><div class="parallel-cards"></div>';
  courses
    .filter((c) => c[3] === "continuous")
    .sort((a, b) => continuousOrder(a) - continuousOrder(b))
    .forEach((c) =>
      parallel.querySelector(".parallel-cards").append(courseButton(c)),
    );
  const issues = courses.filter(orderIssue),
    regular = courses.filter((c) => c[3] !== "continuous" && !isHistorical(c[0])),
    continuous = courses.filter((c) => c[3] === "continuous"),
    validRegular = regular.filter((c) => validCompletion(c[0])),
    n = validRegular.filter(notAlternative).length + bestCompletionPath(validRegular, () => 1),
    total = regular.filter(notAlternative).length + bestCompletionPath(regular, () => 1),
    recordedContinuous = continuous.reduce((sum, c) => sum + (continuousHours[c[0]] || 0), 0),
    validRegularIds = new Set(validRegular.map((c) => c[0])),
    validElectives = selectedOptatives.filter((item) => validRegularIds.has(item.id)),
    validFree = validElectives.filter((item) => item.free).reduce((sum, item) => sum + item.hours, 0),
    validListed = validElectives.filter((item) => !item.free).reduce((sum, item) => sum + item.hours, 0),
    eligibleRequired = validRegular.filter((c) => baseCourseIds.has(c[0]))
      .reduce((sum, c) => sum + c[5], 0),
    // The displayed load includes valid hours; only curricular progress applies elective caps.
    completedHours = eligibleRequired + recordedContinuous + validFree + validListed,
    // For courses with a separate extension target, a listed elective's
    // extension hours cannot also fulfill its ordinary elective workload.
    electiveExtension = config.electiveExtension
      ? validElectives.reduce((sum, item) => sum + electiveExtensionHours(item), 0)
      : 0,
    extensionTarget = config.electiveExtension?.continuousId,
    extensionContribution = extensionTarget
      ? Math.min(electiveExtension, config.electiveExtension.maximum,
          Math.max(0, byId[extensionTarget][5] - (continuousHours[extensionTarget] || 0)))
      : 0,
    countedHours = eligibleRequired - validRegular.filter((c) => !notAlternative(c)).reduce((sum, c) => sum + c[5], 0)
      + bestCompletionPath(validRegular, (c) => c[5]) + recordedContinuous + extensionContribution
      + electiveCredits(validElectives, !!config.electiveExtension).counted,
    available = regular.filter((c) => state(c) === "available" && !electiveRequirementsUnknown(c[0])).length,
    pct = Math.min(100, Math.floor(countedHours * 10000 / config.totalMinimum) / 100);
  document.querySelector("#plan-warning").textContent = issues.length
    ? `⚠ ${issues.length} disciplina${issues.length > 1 ? "s" : ""} com ${issues.some((c) => orderIssue(c) === "correquisito") ? "requisito" : "pré-requisito"} fora de ordem.`
    : "";
  document.querySelector("#completed").innerHTML = `${n} <em>/ ${total}</em>`;
  document.querySelector("#hours").textContent = `${completedHours} h`;
  document.querySelector("#percent").textContent = `${pct.toLocaleString("pt-BR")}%`;
  document.querySelector("#percent").title = `${countedHours} de ${config.totalMinimum} h curriculares`;
  // Resumo lido pelo cartão "Seu curso" da página inicial.
  try {
    localStorage.setItem(`ufcPlanner:progress:${config.id}`,
      JSON.stringify({ percent: pct, hours: countedHours, total: config.totalMinimum, available }));
  } catch {}
  const trackStatus = document.querySelector("#track-status");
  const tracks = electiveTrackProgress();
  trackStatus.hidden = !tracks.length && !completionPaths.length;
  if (completionPaths.length) {
    const workload = new Map(courses.map((c) => [c[0], c[5]]));
    const progress = completionPaths.map(({ name, ids }) => {
      const goal = ids.reduce((sum, id) => sum + (workload.get(id) ?? 0), 0);
      const completed = ids.reduce((sum, id) => sum + (validRegularIds.has(id) ? workload.get(id) : 0), 0);
      return `${name}: ${completed}/${goal} h`;
    });
    trackStatus.textContent = `Conclusão do curso: ${progress.join(" ou ")}.`;
  } else if (tracks.length) {
    const completed = tracks.filter((track) => track.completed >= track.minimum);
    trackStatus.textContent = completed.length
      ? `Ênfase concluída: ${completed.map((track) => track.name).join(", ")}.`
      : "Falta concluir uma ênfase. Acompanhe em Optativas.";
  }
  document.querySelector("#available").textContent = available;
  updateBar(document.querySelector(".overall .bar"), pct,
    `${pct.toLocaleString("pt-BR")}% · ${countedHours} de ${config.totalMinimum} h curriculares`);
  document.querySelector("#remove-semester").hidden = semesterCount <= initialSemesters;
  document.querySelector("#add-semester").disabled = semesterCount >= 18;
  document.querySelector("#semester-limit-warning").textContent = semesterCount > officialMaximumSemesters
    ? `A matriz da UFC prevê até ${officialMaximumSemesters} semestres. Os extras servem só para simulação.`
    : "";
  refreshNavigation();
}
function flashPrereqs(course) {
  let firstCard;
  pendingPrereqs(course).forEach((id) => {
    const card = document.querySelector(`[data-course-id="${id}"]`);
    if (!card) return;
    firstCard ??= card;
    card.classList.remove("needs-attention", "was-locked");
    if (["locked", "inconsistent"].includes(state(byId[id]))) card.classList.add("was-locked");
    void card.offsetWidth;
    card.classList.add("needs-attention");
    setTimeout(
      () => card.classList.remove("needs-attention", "was-locked"),
      2106,
    );
  });
  const target = firstCard || document.querySelector("#detail .valid-hours, #detail ul") || document.querySelector("#detail h3");
  target.scrollIntoView({
    behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
    block: "start",
    inline: "nearest",
  });
}
function hoursDetails(id, total) {
  const values = config.hoursById?.[id];
  const totalLine = `<p class="hours-total">Total: <strong>${total} h</strong></p>`;
  if (!values || values.reduce((sum, hours) => sum + hours, 0) !== total)
    return totalLine + '<p class="hours-unavailable">Sem detalhamento da carga horária.</p>';
  const practicalLabels = {
    est: "Estágio", TK0238: "Estágio",
    ac: "Atividades complementares", ZZ002: "Atividades complementares",
  };
  const labels = ["Aulas", config.practicalLabels?.[id] ?? practicalLabels[id] ?? "Laboratório", "Extensão", "EaD"];
  return totalLine + `<dl class="hours-breakdown">${values
    .map((hours, i) => hours > 0 ? `<div><dt>${labels[i]}</dt><dd>${hours} h</dd></div>` : "")
    .join("")}</dl>` + (config.hoursFromOlderMatrix?.includes(id)
      ? '<p class="hours-unavailable">Detalhamento da matriz anterior.</p>' : "");
}
let panelReturnTarget = null;
function focusPanelHeading(code) {
  const panel = document.querySelector("#panel"), heading = panel.querySelector("h3");
  if (code) {
    const label = document.createElement("div");
    label.className = "subject-code";
    label.textContent = code;
    heading.before(label);
  }
  panel.classList.add("open");
  panel.scrollTop = 0;
  if (heading) {
    heading.tabIndex = -1;
    heading.focus({ preventScroll: true });
  }
}
function closePlannerPanel(restore = true) {
  clearDependentPreview();
  previewPendingPrereqs();
  document.querySelector("#panel").classList.remove("open");
  if (restore && panelReturnTarget) document.querySelector(panelReturnTarget)?.focus();
  panelReturnTarget = null;
}
function requirementSections(c) {
  const nameOf = (id) => displayCourseName(byId[id]?.[2] ?? optativeById.get(id)?.name ?? "Componente fora do catálogo");
  const prerequisites = prerequisiteGroups(c);
  const corequisites = config.corequisites?.[c[0]] ?? [];
  const prereqSection = prerequisites.length
    ? `<p><strong>Pré-requisitos</strong></p><ul>${prerequisites.map((group) =>
        `<li>${group.map(nameOf).join(" ou ")} ${group.some((id) => prerequisiteMet(c, id)) ? "✓" : "(pendente)"}</li>`
      ).join("")}</ul>`
    : "";
  const coreqSection = corequisites.length
    ? `<p><strong>Correquisitos</strong></p><ul>${corequisites.map((id) =>
        `<li>${nameOf(id)}${byId[id] ? "" : " (fora da sua grade)"}</li>`
      ).join("")}</ul><p>Curse junto ou depois. Matrículas não são verificadas.</p>`
    : "";
  return prereqSection + coreqSection;
}
function open(c) {
  panelReturnTarget = `[data-course-id="${CSS.escape(c[0])}"]`;
  previewDependents(c[0]);
  previewPendingPrereqs(c);
  if (c[3] === "continuous") {
    const guidance = config.guidance?.[c[0]];
    const guidanceSection = guidance
      ? `<p>${escapeHTML(guidance[0])} <a href="${escapeHTML(guidance[1])}" target="_blank" rel="noopener">${escapeHTML(guidance[2] ?? "Fonte da UFC")}</a>.</p>`
      : "";
    if (automaticExtension(c[0])) {
      document.querySelector("#detail").innerHTML = `<h3>${displayCourseName(c[2])}</h3>
        <p><strong>${continuousProgress(c[0])} / ${c[5]} h</strong> concluídas</p>
        <p>${escapeHTML(config.electiveExtension.description ?? "Conclua cinco optativas do grupo de extensão. Cada uma soma 64 h aqui e 16 h nas optativas gerais.")}</p>
        <button id="extension-optatives">Ver optativas de extensão</button>`;
      focusPanelHeading();
      document.querySelector("#extension-optatives").onclick = () => openOptatives("Extensão", panelReturnTarget);
      return;
    }
    const current = continuousHours[c[0]] || 0;
    const combined = combinedExtension(c[0]);
    const extensionNote = combined
      ? `<p><strong>${continuousProgress(c[0])} / ${c[5]} h</strong> concluídas, incluindo optativas de extensão.</p><p>Registre abaixo só as ações validadas. As horas das optativas concluídas são somadas automaticamente.</p><button id="extension-optatives">Ver optativas de extensão</button>`
      : config.electiveExtension?.continuousId === c[0]
        ? `<p>Registre só as ações de extensão. Até ${config.electiveExtension.maximum} h de extensão em optativas contam à parte.</p>`
        : "";
    document.querySelector("#detail").innerHTML =
      `<h3>${displayCourseName(c[2])}</h3>${hoursDetails(c[0], c[5])}${extensionNote}${guidanceSection}<div class="hour-entry"><label for="hours-input">Horas concluídas</label><input id="hours-input" type="number" inputmode="numeric" min="0" max="${c[5]}" step="1" value="${current}"></div><button id="save-hours">Salvar horas</button>`;
    focusPanelHeading();
    document.querySelector("#extension-optatives")?.addEventListener("click",
      () => openOptatives("Extensão", panelReturnTarget));
    document.querySelector("#save-hours").onclick = () => {
      const value = Math.max(
        0,
        Math.min(
          c[5],
          Number(document.querySelector("#hours-input").value) || 0,
        ),
      );
      savePlan(() => {
        continuousHours[c[0]] = value;
        render();
        open(c);
      });
    };
    return;
  }
  const guidance = config.guidance?.[c[0]],
    minimum = config.minimumBefore?.[c[0]],
    alternate = config.enrolmentAlternatives?.[c[0]];
  const moveSection = `<details class="move-course"><summary>Mover de semestre</summary><label class="semester-select" for="move-semester">Novo semestre</label><select id="move-semester">${semesterOptions(c[3], electiveSemesterMinimum(c[0]))}</select><button id="move-course">Mover disciplina</button></details>`;
  const guidanceSection = guidance ? `<p><strong>Regra da UFC:</strong> ${guidance[0]} <a href="${guidance[1]}" target="_blank" rel="noopener">${guidance[2] ?? "Manual oficial"}</a>.</p>` : "";
  const hoursSection = minimum ? `<p class="valid-hours"><strong>Horas válidas:</strong> ${academicHoursBefore(c[0]).toLocaleString("pt-BR")} / ${minimum.toLocaleString("pt-BR")} h.</p>` : "";
  const enrolmentSection = alternate && !validCompletion(alternate)
    ? `<p><label><input type="checkbox" id="stage-enrolled" ${enrolled.has(alternate) ? "checked" : ""}> Já estou matriculado em Estágio Supervisionado</label></p>` : "";
  const historical = isHistorical(c[0]);
  const inconsistent = state(c) === "inconsistent";
  const can = state(c) !== "locked";
  const action = done.has(c[0]) ? "Marcar como não concluída"
    : can ? "Marcar como concluída"
    : pendingPrereqs(c).length ? "Destacar pré-requisitos" : "Ver horas válidas";
  document.querySelector("#detail").innerHTML =
    `<h3>${displayCourseName(c[2])}</h3>${hoursDetails(c[0], c[5])}${moveSection}${c[7] ? `<p><strong>Regra:</strong> ${c[7]}</p>` : ""}${requirementSections(c)}${electiveTrackLabel(c[0])}${electiveRequirementsUnknown(c[0]) ? `<p>${escapeHTML(electiveRequirementNotice(c[0]))}</p>` : ""}${guidanceSection}${hoursSection}${enrolmentSection}${historical ? '<p class="free-hours-warning">Optativa da matriz anterior. Só conta se a equivalência for confirmada.</p>' : ""}${inconsistent ? '<p class="free-hours-warning">Conclusão salva, mas só conta e libera disciplinas após cumprir os pré-requisitos.</p>' : ""}<button id="toggle" class="${!can && !done.has(c[0]) ? "locked-action" : ""}">${action}</button>`;
  focusPanelHeading(c[1]);
  document.querySelector("#move-course").onclick = () => {
    const target = Number(document.querySelector("#move-semester").value);
    savePlan(() => {
      if (!Number.isInteger(target) || target < electiveSemesterMinimum(c[0]) || target > semesterCount || target === c[3]) return false;
      placeCourse(c, target);
      render();
      open(c);
      const note = document.createElement("p");
      note.setAttribute("role", "status");
      note.textContent = `Disciplina movida para o ${termName(target)}.`;
      document.querySelector("#detail h3").after(note);
    });
  };
  const enrollmentInput = document.querySelector("#stage-enrolled");
  if (enrollmentInput) enrollmentInput.onchange = () => {
    const checked = enrollmentInput.checked;
    savePlan(() => {
      if (checked) enrolled.add(alternate);
      else enrolled.delete(alternate);
      render();
      open(c);
      document.querySelector("#stage-enrolled")?.focus();
    });
  };
  document.querySelector("#toggle").onclick = () => {
    if (!can && !done.has(c[0])) {
      flashPrereqs(c);
      return;
    }
    savePlan(() => {
      if (done.has(c[0])) {
        done.delete(c[0]);
        previewFadeIds.clear();
      } else {
        done.add(c[0]);
        previewFadeIds = new Set(
          courses
            .filter(
              (item) => needsCourse(item, c[0]) && state(item) === "available",
            )
            .map((item) => item[0]),
        );
      }
      render();
      open(c);
      setTimeout(() => previewFadeIds.clear(), 270);
    });
  };
}
function semesterOptions(current = 0, minimum = 1) {
  return Array.from(
    { length: semesterCount - minimum + 1 },
    (_, i) => `<option value="${i + minimum}" ${i + minimum === current ? "selected" : ""}>${i + minimum}º semestre</option>`,
  ).join("");
}
function placeOptative(choice, warning = "") {
  const minimum = electiveSemesterMinimum(choice.id);
  const group = electiveGroupOf(choice.id);
  const variantWarning = variantConflict(group, choice.id, new Set(selectedOptatives.map((item) => item.id)));
  warning ||= variantWarning;
  const groupNote = group?.enrollmentNote ? `<p>${escapeHTML(group.enrollmentNote)}</p>` : "";
  const manualGroups = manualElectiveGroupsFor(choice);
  const manualForm = manualGroups.length
    ? `<div class="hour-entry"><strong>Horas aprovadas por grupo</strong><p>Preencha só se a coordenação já aprovou a classificação.</p>${manualGroups.map(({ id, name }) => `<label for="elective-hours-${id}">${escapeHTML(name)}</label><input id="elective-hours-${id}" type="number" min="0" max="${choice.hours}" step="1" inputmode="numeric" placeholder="0 h" value="${escapeHTML(choice.groupHours?.[id] ?? "")}">`).join("")}</div>`
    : "";
  document.querySelector("#detail").innerHTML =
    `<h3>${displayCourseName(choice.name)}</h3>${hoursDetails(choice.id, choice.hours)}${requirementSections(optativeCourse(choice))}${electiveTrackLabel(choice.id)}${electiveRequirementsUnknown(choice.id) ? `<p>${escapeHTML(electiveRequirementNotice(choice.id))}</p>` : ""}${groupNote}${manualForm}${warning ? `<p class="free-hours-warning" role="status">${warning}</p>` : ""}<label class="semester-select" for="optative-semester">Semestre</label><select id="optative-semester">${semesterOptions(0, minimum)}</select><button id="confirm-optative" ${variantWarning ? "disabled" : ""}>Adicionar à grade</button>`;
  focusPanelHeading(choice.code);
  addCatalogReturn();
  document.querySelector("#confirm-optative").onclick = () => {
    const values = manualGroups.map(({ id }) => [id, Number(document.getElementById(`elective-hours-${id}`).value)]);
    const invalid = values.some(([, n]) => !Number.isInteger(n) || n < 0)
      || values.reduce((sum, [, n]) => sum + n, 0) > choice.hours;
    if (invalid) {
      alert(`Distribua no máximo ${choice.hours} h entre os grupos, em números inteiros.`);
      return;
    }
    const groupHours = Object.fromEntries(values);
    const semester = Number(document.querySelector("#optative-semester").value);
    savePlan(() => {
      if (byId[choice.id]) return false;
      const conflict = variantConflict(group, choice.id, new Set(selectedOptatives.map((item) => item.id)));
      if (conflict) { placeOptative(choice, conflict); return false; }
      if (!Number.isInteger(semester) || semester < minimum || semester > semesterCount) {
        placeOptative({ ...choice, groupHours }, "Semestre removido. Escolha outro.");
        document.querySelector("#optative-semester").focus();
        return false;
      }
      const course = optativeCourse({ ...choice, semester });
      selectedOptatives.push({ ...choice, semester, ...(values.length ? { groupHours } : {}) });
      courses.push(course);
      byId[choice.id] = course;
      render();
      closePlannerPanel();
    });
  };
}
function usedFreeHours() {
  return selectedOptatives
    .filter((item) => item.free)
    .reduce((total, item) => total + item.hours, 0);
}
function freeHoursWarning(used) {
  const excess = used - config.freeHours;
  return excess > 0
    ? `<p class="free-hours-warning"><strong>${excess} h acima do limite de optativas livres.</strong> Suas disciplinas continuam na grade. Para ajustar, use “Remover” em Optativas.</p>`
    : "";
}
function openFreeOptative() {
  const used = usedFreeHours(),
    remaining = config.freeHours - used;
  const form = remaining > 0
    ? `<div class="hour-entry"><label for="free-name">Nome da disciplina</label><input id="free-name" type="text" placeholder="Nome da optativa"><label for="free-hours">Carga horária</label><input id="free-hours" type="number" inputmode="numeric" min="1" max="${remaining}" step="1" placeholder="Até ${remaining} h"></div><button id="continue-free">Escolher semestre</button>`
    : `<p>${remaining === 0 ? "Limite de optativas livres atingido." : "Não dá para adicionar mais optativas livres enquanto houver horas acima do limite."}</p>`;
  document.querySelector("#detail").innerHTML =
    `<h3>Optativa Livre</h3><p>${used} / ${config.freeHours} h utilizadas</p>${freeHoursWarning(used)}${form}`;
  focusPanelHeading();
  addCatalogReturn();
  if (remaining <= 0) return;
  document.querySelector("#continue-free").onclick = () => {
    const name = document.querySelector("#free-name").value.trim(),
      hours = Number(document.querySelector("#free-hours").value);
    if (!name || !Number.isInteger(hours) || hours < 1 || hours > remaining) {
      alert(`Informe nome e uma carga entre 1 e ${remaining} h.`);
      return;
    }
    placeOptative({ id: `free-${Date.now()}`, name, hours, free: true });
  };
}
function removeOptative(id) {
  savePlan(() => {
    const courseIndex = courses.findIndex((course) => course[0] === id);
    if (courseIndex >= 0) courses.splice(courseIndex, 1);
    delete byId[id];
    Object.values(semesterOrder).forEach((list) => {
      const index = list.indexOf(id);
      if (index >= 0) list.splice(index, 1);
    });
    done.delete(id);
    selectedOptatives = selectedOptatives.filter((item) => item.id !== id);
    render();
    openOptatives();
  });
}
const normalizeSearch = (value) =>
  value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
function electiveTrackProgress() {
  return (config.electiveTracks ?? []).map((track) => ({
    ...track,
    completed: track.ids.reduce((sum, id) => sum + (validCompletion(id) ? byId[id][5] : 0), 0),
  }));
}
function electiveTrackDetails() {
  const tracks = electiveTrackProgress();
  if (!tracks.length) return "";
  return `<details class="elective-tracks"><summary>Ênfases: ${tracks.filter((t) => t.completed >= t.minimum).length} concluídas</summary>
    <p>O SIGAA exige uma ênfase. As horas dela fazem parte das optativas.</p>
    <dl>${tracks.map((t) => `<div><dt>${escapeHTML(t.name)}</dt><dd>${t.completed} / ${t.minimum} h</dd></div>`).join("")}</dl></details>`;
}
function electiveTrackLabel(id) {
  const track = config.electiveTracks?.find((t) => t.ids.includes(id));
  const group = config.electiveGroups?.find((entry) => entry.ids.includes(id));
  if (group) return `<p><strong>Grupo:</strong> ${escapeHTML(group.name)}</p>`;
  if (extensionCatalogId(id))
    return '<p><strong>Grupo:</strong> Extensão</p>';
  return track ? `<p><strong>Ênfase:</strong> ${escapeHTML(track.name)}</p>` : "";
}
let catalogQuery = "";
function addCatalogReturn() {
  const back = document.createElement("button");
  back.className = "catalog-return";
  back.innerHTML = '<svg class="icon reverse" aria-hidden="true"><use href="#arrow-icon"/></svg>Voltar ao catálogo';
  back.onclick = () => openOptatives(catalogQuery, panelReturnTarget);
  document.querySelector("#detail").prepend(back);
}
function openOptatives(query = "", returnTarget = "#optatives") {
  panelReturnTarget = returnTarget;
  clearDependentPreview();
  previewPendingPrereqs();
  const freeHours = usedFreeHours();
  const freeButton = config.freeHours > 0 || freeHours > 0
    ? `<button class="free-optative" id="free-optative">Optativa Livre <span>${freeHours} / ${config.freeHours} h</span></button>${freeHoursWarning(freeHours)}`
    : "";
  const progress = electiveCredits(selectedOptatives.filter((item) => validCompletion(item.id)), !!config.electiveExtension);
  const extension = config.electiveExtension;
  const extensionGroup = extension?.automatic || extension?.combined;
  const groups = progress.groups.length || extensionGroup
    ? `<dl class="elective-groups">${progress.ordinaryMinimum > 0 ? `<div><dt>Optativas Gerais</dt><dd>${Math.min(progress.ordinary, progress.ordinaryMinimum)} / ${progress.ordinaryMinimum} h</dd></div>` : ""}${extensionGroup ? `<div><dt>Extensão</dt><dd>${continuousProgress(extension.continuousId)} / ${byId[extension.continuousId][5]} h</dd></div>` : ""}${progress.groups.map((g) => `<div><dt>${escapeHTML(g.name)}</dt><dd>${Math.min(g.completed, g.minimum)} / ${g.minimum} h</dd></div>`).join("")}</dl>`
    : "";
  document.querySelector("#detail").innerHTML =
    `<h3>${escapeHTML(config.electivesLabel ?? "Optativas")}</h3>${electiveTrackDetails()}${config.electiveNotice ? `<p>${config.electiveNotice}</p>` : ""}${groups}${freeButton}${selectedOptatives.length ? `<div class="added-optatives"><strong>Adicionadas à grade</strong>${selectedOptatives.map((item) => `<div><span>${displayCourseName(item.name)}${item.historical ? " (catálogo anterior)" : ""}</span><button data-remove-optative="${item.id}" aria-label="Remover ${displayCourseName(item.name)}">Remover</button></div>`).join("")}</div>` : ""}<input class="optative-search" id="optative-search" type="search" aria-label="Buscar optativa" placeholder="Buscar optativa"><div class="optative-list">${optatives
      .map(({ id, name, hours }, index) => {
        const selected = selectedOptatives.some((item) => item.id === id);
        const group = config.electiveGroups?.find((entry) => entry.ids.includes(id));
        const extension = extensionCatalogId(id);
        return `<button class="optative-choice" data-index="${index}" ${selected ? "disabled" : ""}><span>${displayCourseName(name)}</span><small>${selected ? "adicionada" : group ? `${escapeHTML(group.name)} · ${hours} h` : extension ? `Extensão · ${hours} h` : `${hours} h`}</small></button>`;
      })
      .join("")}</div>`;
  focusPanelHeading();
  document.querySelector("#free-optative")?.addEventListener("click", openFreeOptative);
  const search = document.querySelector("#optative-search");
  search.value = query;
  const empty = document.createElement("p");
  empty.setAttribute("role", "status");
  search.after(empty);
  const filter = () => {
    catalogQuery = search.value;
    const text = normalizeSearch(search.value.trim());
    document.querySelectorAll(".optative-choice").forEach((button) => {
      const { name, id } = optatives[Number(button.dataset.index)];
      const extension = extensionCatalogId(id);
      const trackName = [...(config.electiveTracks ?? []), ...(config.electiveGroups ?? [])].find((t) => t.ids.includes(id))?.name ?? "";
      button.hidden = !!text && !(extension && text === "extensao")
        && !normalizeSearch(name).includes(text) && !normalizeSearch(trackName).includes(text);
    });
    empty.textContent = document.querySelector(".optative-choice:not([hidden])") ? "" : "Nenhuma optativa encontrada.";
  };
  search.oninput = filter;
  filter();
  document
    .querySelectorAll("[data-remove-optative]")
    .forEach(
      (button) =>
        (button.onclick = () => removeOptative(button.dataset.removeOptative)),
    );
  document.querySelectorAll(".optative-choice").forEach(
    (button) =>
      (button.onclick = () => {
        const item = optatives[Number(button.dataset.index)];
        placeOptative(item);
      }),
  );
}
document.querySelector("#close").onclick = () => closePlannerPanel();
document.querySelector("#panel").addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    event.preventDefault();
    closePlannerPanel();
  }
});
const resetButton = document.querySelector("#reset");
let resetConfirmationTimer = null;
function restartGrade() {
  done.clear();
  enrolled.clear();
  Object.keys(continuousHours).forEach((id) => delete continuousHours[id]);
  courses
    .filter((c) => !baseCourseIds.has(c[0]))
    .forEach((c) => delete byId[c[0]]);
  courses.splice(
    0,
    courses.length,
    ...courses.filter((c) => baseCourseIds.has(c[0])),
  );
  selectedOptatives = [];
  courses.forEach((c) => (c[3] = defaultSemesters[c[0]]));
  semesterCount = initialSemesters;
  semesterOrder = JSON.parse(JSON.stringify(defaultSemesterOrder));
  previewFadeIds.clear();
  clearDependentPreview();
  previewPendingPrereqs();
  render();
  document.querySelector("#panel").classList.remove("open");
}
function resetButtonLabel() {
  clearTimeout(resetConfirmationTimer);
  resetConfirmationTimer = null;
  resetButton.textContent = "Recomeçar";
  resetButton.removeAttribute("data-confirming");
}
resetButton.onclick = () => {
  if (resetButton.dataset.confirming) {
    resetButtonLabel();
    savePlan(restartGrade);
    return;
  }
  resetButton.dataset.confirming = "true";
  resetButton.textContent = "Tem certeza?";
  resetConfirmationTimer = setTimeout(resetButtonLabel, 8000);
};
document.querySelector("#optatives").hidden = !optativeById.size && !config.electiveMinimum && !config.freeHours;
document.querySelector("#optatives").textContent = config.electivesLabel ?? "Optativas";
document.querySelector("#optatives").onclick = () => openOptatives();
document.querySelector("#add-semester").onclick = () => {
  if (semesterCount >= 18) return;
  savePlan(() => {
    if (semesterCount >= 18) return false;
    semesterCount++;
    render();
  });
};
document.querySelector("#remove-semester").onclick = () => {
  if (courses.some((c) => c[3] === semesterCount)) {
    alert("Mova as disciplinas do último semestre antes de removê-lo.");
    return;
  }
  savePlan(() => {
    if (semesterCount <= initialSemesters || courses.some((c) => c[3] === semesterCount)) return false;
    delete semesterOrder[String(semesterCount)];
    semesterCount--;
    render();
  });
};
window.addEventListener("storage", (event) => {
  if (event.key !== planKey && event.key !== null) return;
  const latest = storageRead(planKey);
  if (latest !== currentRaw)
    refreshFromStorage(latest, "Grade atualizada em outra aba.");
});
// A busca realça resultados na matriz completa, sem filtrar as dependências.
function setupGridNavigation() {
  const grid = document.querySelector("#grid");
  const prev = document.querySelector("#prev-term");
  const next = document.querySelector("#next-term");
  const help = document.querySelector(".grid-help");
  const behavior = () => matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth";

  function updateArrows() {
    prev.disabled = grid.scrollLeft < 1;
    next.disabled = grid.scrollLeft + grid.clientWidth >= grid.scrollWidth - 1;
  }
  function step(direction) {
    const width = grid.children[1].offsetLeft - grid.children[0].offsetLeft;
    const current = grid.scrollLeft / width;
    const target = direction > 0 ? Math.floor(current + .01) + 1 : Math.ceil(current - .01) - 1;
    grid.scrollTo({ left: target * width, behavior: behavior() });
  }
  prev.onclick = () => step(-1);
  next.onclick = () => step(1);
  grid.addEventListener("scroll", updateArrows, { passive: true });
  new ResizeObserver(updateArrows).observe(grid);
  document.addEventListener("click", event => {
    if (!help.contains(event.target)) help.open = false;
  });

  const toggle = document.querySelector("#find-subject");
  const search = document.querySelector("#subject-search");
  const input = document.querySelector("#subject-query");
  const count = document.querySelector("#match-count");
  const previousMatch = document.querySelector("#prev-match");
  const nextMatch = document.querySelector("#next-match");
  let matches = [];
  let index = 0;
  function selectMatch(position, reveal) {
    matches[index]?.classList.remove("match-active");
    index = matches.length ? (position + matches.length) % matches.length : 0;
    count.textContent = !input.value.trim() ? "" : matches.length ? `${index + 1} de ${matches.length}` : "Sem resultados";
    previousMatch.disabled = nextMatch.disabled = matches.length < 2;
    const card = matches[index];
    if (!card) return;
    card.classList.add("match-active");
    if (reveal) card.scrollIntoView({ inline: "nearest", block: "nearest", behavior: behavior() });
  }
  function find(reveal = true) {
    const tokens = normalizeSearch(input.value).split(/\s+/).filter(Boolean);
    const selected = matches[index]?.dataset.courseId;
    matches = [];
    for (const card of document.querySelectorAll(".course")) {
      const [, code, name] = byId[card.dataset.courseId];
      const text = normalizeSearch(`${code} ${name}`);
      const match = tokens.length > 0 && tokens.every(token => text.includes(token));
      card.classList.remove("match-active");
      card.classList.toggle("match", match);
      if (match) matches.push(card);
    }
    selectMatch(reveal ? 0 : Math.max(0, matches.findIndex(card => card.dataset.courseId === selected)), reveal);
  }
  function showSearch(open) {
    search.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
    if (!open) input.value = "";
    find(false);
    (open ? input : toggle).focus();
  }
  toggle.onclick = () => showSearch(search.hidden);
  document.querySelector("#close-search").onclick = () => showSearch(false);
  previousMatch.onclick = () => selectMatch(index - 1, true);
  nextMatch.onclick = () => selectMatch(index + 1, true);
  input.oninput = () => find();
  input.onkeydown = event => {
    if (event.key === "Enter" && matches.length) {
      event.preventDefault();
      matches[index].click();
    }
  };
  document.addEventListener("keydown", event => {
    if (event.defaultPrevented || document.querySelector("dialog[open]")) return;
    if (event.key === "Escape") {
      if (help.open) {
        help.open = false;
        help.querySelector("summary").focus();
      } else if (!search.hidden) {
        event.preventDefault();
        showSearch(false);
      }
    }
    if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey &&
        !event.target.matches("input, select, textarea") && !document.querySelector(".panel.open")) {
      event.preventDefault();
      showSearch(true);
    }
  });

  return () => {
    updateArrows();
    if (!search.hidden) find(false);
  };
}

const refreshNavigation = setupGridNavigation();
render();
if (storageUnavailable) storageMessage("O navegador não permite salvar a grade.");
}
