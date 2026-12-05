(function () {
  "use strict";
  const data = window.ATLAS_DATA;
  if (!data) return;

  const modeButtons = document.getElementById("mode-buttons");
  const modeDescription = document.getElementById("mode-description");
  const nodeList = document.getElementById("node-list");
  const detail = document.getElementById("detail");
  const hotspots = Array.from(document.querySelectorAll(".atlas-hotspot"));
  const nodesById = new Map(data.nodes.map((node) => [node.id, node]));
  let activeMode = data.modes[0] ? data.modes[0].id : null;
  let activeNode = null;

  function visibleIds() {
    const ids = data.mode_nodes[activeMode];
    return new Set(ids && ids.length ? ids : data.nodes.map((node) => node.id));
  }

  function describe(node) {
    return node.name + " — " + node.ecosystem + ". " + node.description;
  }

  function syncHotspots() {
    const ids = visibleIds();
    for (const hotspot of hotspots) {
      const inMode = ids.has(hotspot.dataset.node);
      hotspot.hidden = !inMode;
      hotspot.disabled = !inMode;
      hotspot.tabIndex = inMode ? 0 : -1;
      hotspot.setAttribute("aria-hidden", String(!inMode));
      hotspot.setAttribute("aria-pressed", String(hotspot.dataset.node === activeNode));
    }
  }

  function selectNode(id) {
    const node = nodesById.get(id);
    if (!node) return;
    if (!visibleIds().has(id)) return;
    activeNode = id;
    for (const button of nodeList.querySelectorAll("button")) {
      button.setAttribute("aria-pressed", String(button.dataset.node === id));
    }
    syncHotspots();
    renderDetail(node);
  }

  function evidenceLink(id) {
    const source = data.source_index && data.source_index[id];
    if (!source) return `<span class="tag">${escapeHtml(id)}</span>`;
    const label = `${id} · ${source.title}`;
    const description = source.evidence_type + " · " + source.verification;
    if (source.url && source.url.startsWith("https://")) {
      return `<a class="tag" href="${escapeAttr(source.url)}" title="${escapeAttr(description)}">${escapeHtml(label)}</a>`;
    }
    return `<span class="tag" title="${escapeAttr(description)}">${escapeHtml(label)}</span>`;
  }

  function renderDetail(node) {
    const relationships = node.relationships.map((relationship) => {
      const target = nodesById.get(relationship.target);
      const label = target ? target.name : relationship.target;
      const semantics = relationship.semantics || "";
      return `<li><strong>${escapeHtml(label)}</strong> — <span class="conceptual">${escapeHtml(relationship.type.replaceAll("_", " "))}</span>. ${escapeHtml(semantics)}</li>`;
    }).join("");
    const evidence = node.evidence_ids.length
      ? `<p>${node.evidence_ids.map(evidenceLink).join("")}</p>`
      : "<p>No public evidence ID; this capability is described at an approved level of disclosure.</p>";
    const documentation = node.public_documentation
      ? `<p><a href="${escapeAttr(node.public_documentation)}">Public documentation</a></p>`
      : "<p>No public documentation link.</p>";
    detail.innerHTML = `
      <h3>${escapeHtml(node.name)}</h3>
      <p>${escapeHtml(node.description)}</p>
      <dl>
        <dt>Ecosystem</dt><dd>${escapeHtml(node.ecosystem)}</dd>
        <dt>Discipline</dt><dd>${escapeHtml(node.discipline)}</dd>
        <dt>Maturity</dt><dd>${escapeHtml(node.maturity)}</dd>
        <dt>Problem</dt><dd>${escapeHtml(node.problem_solved)}</dd>
      </dl>
      <h4>Relationships</h4>
      <ul>${relationships}</ul>
      <h4>Evidence</h4>
      ${evidence}
      ${documentation}
    `;
  }

  function renderNodes() {
    const ids = Array.from(visibleIds()).filter((id) => nodesById.has(id));
    nodeList.innerHTML = "";
    for (const id of ids) {
      const node = nodesById.get(id);
      const item = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      button.dataset.node = id;
      button.setAttribute("aria-pressed", String(id === activeNode));
      button.innerHTML = `<span>${escapeHtml(node.name)}</span><small>${escapeHtml(node.ecosystem)} · ${escapeHtml(node.discipline)}</small>`;
      button.addEventListener("click", () => selectNode(id));
      button.addEventListener("keydown", (event) => {
        if (event.key !== "ArrowDown" && event.key !== "ArrowUp") return;
        event.preventDefault();
        const buttons = Array.from(nodeList.querySelectorAll("button"));
        const index = buttons.indexOf(button);
        const next = event.key === "ArrowDown"
          ? buttons[(index + 1) % buttons.length]
          : buttons[(index - 1 + buttons.length) % buttons.length];
        next.focus();
      });
      item.appendChild(button);
      nodeList.appendChild(item);
    }
    activeNode = null;
    if (ids.length) {
      selectNode(ids[0]);
    } else {
      syncHotspots();
      detail.innerHTML = "<p>No capability is available in this view.</p>";
    }
  }

  function renderModes() {
    modeButtons.innerHTML = "";
    for (const mode of data.modes) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = mode.label;
      button.dataset.mode = mode.id;
      button.setAttribute("aria-pressed", String(mode.id === activeMode));
      button.addEventListener("click", () => {
        activeMode = mode.id;
        activeNode = null;
        for (const other of modeButtons.querySelectorAll("button")) {
          other.setAttribute("aria-pressed", String(other.dataset.mode === activeMode));
        }
        modeDescription.textContent = mode.description;
        syncHotspots();
        renderNodes();
      });
      modeButtons.appendChild(button);
    }
    const current = data.modes.find((mode) => mode.id === activeMode);
    modeDescription.textContent = current ? current.description : "";
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (character) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
    }[character]));
  }

  function escapeAttr(value) {
    return escapeHtml(value);
  }

  for (const hotspot of hotspots) {
    const node = nodesById.get(hotspot.dataset.node);
    if (!node) continue;
    hotspot.title = describe(node);
    hotspot.setAttribute("aria-label", "Inspect " + describe(node));
    hotspot.addEventListener("click", () => selectNode(hotspot.dataset.node));
  }

  renderModes();
  renderNodes();
})();
