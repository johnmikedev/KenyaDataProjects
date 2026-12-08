// Small chart kit shared by every project page. Needs d3 v7 on the page.
// Every chart: thin marks, recessive axes, a hover/focus tooltip, a legend
// when there is more than one series, and a table view under the chart.
(function () {
  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const SERIES = ["--s1", "--s2", "--s3", "--s4", "--s5", "--s6"];
  const color = (i) => css(SERIES[i % SERIES.length]);
  const el = (tag, cls, parent) => { const n = document.createElement(tag); if (cls) n.className = cls; if (parent) parent.appendChild(n); return n; };

  // Re-render on resize and on light/dark switch, keeping the last options.
  function responsive(root, draw) {
    let last = 0;
    const run = () => { const w = root.clientWidth; if (w && w !== last) { last = w; draw(w); } };
    new ResizeObserver(run).observe(root);
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { last = 0; run(); });
    run();
  }

  function frame(root, width, height, m) {
    root.querySelectorAll("svg, .tip").forEach((n) => n.remove());
    const svg = d3.select(root).append("svg").attr("viewBox", `0 0 ${width} ${height}`).attr("role", "img");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const tip = el("div", "tip", root);
    return { svg, g, tip, w: width - m.l - m.r, h: height - m.t - m.b };
  }

  function showTip(root, tip, x, y, title, rows) {
    tip.replaceChildren();
    const t = el("div", "t", tip); t.textContent = title;
    rows.forEach((r) => {
      const row = el("div", "r", tip);
      const k = el("span", "k", row);
      if (r.color) { const i = el("i", "", k); i.style.background = r.color; }
      const lab = el("span", "", k); lab.textContent = r.label;
      const b = el("b", "", row); b.textContent = r.value;
    });
    tip.style.opacity = 1;
    const rw = root.clientWidth, tw = tip.offsetWidth, th = tip.offsetHeight;
    let left = x + 14; if (left + tw > rw) left = x - tw - 14; if (left < 0) left = 0;
    let top = y - th / 2; if (top < 0) top = 0;
    tip.style.left = left + "px"; tip.style.top = top + "px";
  }
  const hideTip = (tip) => { tip.style.opacity = 0; };

  function legend(container, items, kind) {
    if (!container) return;
    container.replaceChildren();
    if (items.length < 2) return;
    container.classList.add("legend");
    items.forEach((it) => {
      const s = el("span", "", container);
      const i = el("i", kind === "line" ? "line" : "", s); i.style.background = it.color;
      const t = el("span", "", s); t.textContent = it.name;
    });
  }

  function table(container, columns, rows) {
    if (!container) return;
    container.replaceChildren();
    const d = el("details", "table", container);
    const s = el("summary", "", d); s.textContent = "Show the numbers as a table";
    const wrap = el("div", "scroll", d);
    const tb = el("table", "", wrap);
    const tr = el("tr", "", el("thead", "", tb));
    columns.forEach((c) => { const th = el("th", "", tr); th.textContent = c; });
    const body = el("tbody", "", tb);
    rows.forEach((r) => { const row = el("tr", "", body); r.forEach((v) => { const td = el("td", "", row); td.textContent = v; }); });
  }

  // ---- Line chart -------------------------------------------------------
  // opts: series [{name, values:[[x,y],...], color?, muted?, width?}], xType "time"|"year",
  // yFmt(v), tipFmt(v), xTipFmt(x), height, yZero, endLabels, legendEl, tableEl, yTicks
  function line(root, opts) {
    const xType = opts.xType || "year";
    const parse = xType === "time" ? (s) => d3.timeParse("%Y-%m")(s) : (v) => +v;
    const series = opts.series.map((s, i) => ({
      ...s,
      col: s.color || (s.muted ? css("--muted-line") : color(s.slot ?? i)),
      pts: s.values.map(([x, y]) => [parse(x), y]),
    }));
    legend(opts.legendEl, series.filter((s) => !s.muted || opts.legendMuted).map((s) => ({ name: s.name, color: s.col })), "line");

    responsive(root, (width) => {
      const small = width < 560;
      const m = { t: 12, r: opts.endLabels && !small ? 92 : 14, b: 28, l: 52 };
      const height = opts.height || Math.max(260, Math.min(420, width * 0.48));
      const { g, tip, w, h } = frame(root, width, height, m);
      const all = series.flatMap((s) => s.pts.filter((p) => p[1] != null));
      const x = (xType === "time" ? d3.scaleTime() : d3.scaleLinear()).domain(d3.extent(all, (p) => p[0])).range([0, w]);
      const yMin = opts.yZero === false ? d3.min(all, (p) => p[1]) : Math.min(0, d3.min(all, (p) => p[1]));
      const y = d3.scaleLinear().domain([yMin, d3.max(all, (p) => p[1]) * 1.03]).nice().range([h, 0]);
      const yAxis = d3.axisLeft(y).ticks(opts.yTicks || 5).tickSize(-w).tickFormat(opts.yFmt || d3.format(","));
      g.append("g").call(yAxis).call((a) => a.select(".domain").remove()).call((a) => a.selectAll("text").attr("x", -8));
      const xAxis = d3.axisBottom(x).ticks(small ? 4 : 8).tickSizeOuter(0);
      if (xType === "year") xAxis.tickFormat(d3.format("d"));
      g.append("g").attr("transform", `translate(0,${h})`).call(xAxis).call((a) => a.selectAll(".tick line").remove());

      const ln = d3.line().defined((p) => p[1] != null).x((p) => x(p[0])).y((p) => y(p[1]));
      const order = [...series].sort((a, b) => (b.muted ? 1 : 0) - (a.muted ? 1 : 0));
      order.forEach((s) => {
        g.append("path").attr("fill", "none").attr("stroke", s.col).attr("stroke-width", s.width || (s.muted ? 1.5 : 2))
          .attr("stroke-linejoin", "round").attr("stroke-linecap", "round").attr("d", ln(s.pts));
      });

      if (opts.endLabels && !small) {
        const ends = series.filter((s) => !s.muted || opts.labelMuted).map((s) => {
          const last = [...s.pts].reverse().find((p) => p[1] != null);
          return { s, y: y(last[1]), x: x(last[0]) };
        }).sort((a, b) => a.y - b.y);
        for (let i = 1; i < ends.length; i++) if (ends[i].y - ends[i - 1].y < 15) ends[i].y = ends[i - 1].y + 15;
        ends.forEach((e) => g.append("text").attr("class", "endlabel").attr("x", w + 8).attr("y", e.y).attr("dy", "0.35em").text(e.s.name));
      }

      // Crosshair snaps to the nearest x; the tooltip lists every series there.
      const xs = Array.from(new Set(all.map((p) => +p[0]))).sort((a, b) => a - b);
      const cross = g.append("line").attr("class", "crosshair").attr("y1", 0).attr("y2", h).style("opacity", 0);
      const dots = g.append("g");
      const fmtX = opts.xTipFmt || (xType === "time" ? d3.timeFormat("%b %Y") : (v) => String(v));
      const tipFmt = opts.tipFmt || opts.yFmt || d3.format(",");
      const at = (xv) => {
        cross.attr("x1", x(xv)).attr("x2", x(xv)).style("opacity", 1);
        dots.selectAll("*").remove();
        const rows = [];
        series.forEach((s) => {
          const p = s.pts.find((q) => +q[0] === +xv && q[1] != null);
          if (!p) return;
          dots.append("circle").attr("cx", x(p[0])).attr("cy", y(p[1])).attr("r", 4).attr("fill", s.col).attr("stroke", css("--surface")).attr("stroke-width", 2);
          rows.push({ label: s.name, value: tipFmt(p[1]), color: s.col, v: p[1] });
        });
        rows.sort((a, b) => b.v - a.v);
        const px = x(xv) + m.l, py = d3.mean(rows.map((r) => y(r.v))) + m.t;
        showTip(root, tip, px * root.clientWidth / width, py * root.clientWidth / width, fmtX(xType === "time" ? new Date(xv) : xv), rows);
      };
      const nearest = (mx) => { const v = x.invert(mx); const i = d3.bisectCenter(xs, +v); return xs[i]; };
      let focusIdx = xs.length - 1;
      g.append("rect").attr("width", w).attr("height", h).attr("fill", "transparent").attr("tabindex", 0)
        .attr("aria-label", opts.ariaLabel || "Chart. Use left and right arrow keys to read values.")
        .on("pointermove", (ev) => { const [mx] = d3.pointer(ev); at(nearest(mx)); })
        .on("pointerleave blur", () => { cross.style("opacity", 0); dots.selectAll("*").remove(); hideTip(tip); })
        .on("focus", () => at(xs[focusIdx]))
        .on("keydown", (ev) => {
          if (ev.key === "ArrowLeft") focusIdx = Math.max(0, focusIdx - 1);
          else if (ev.key === "ArrowRight") focusIdx = Math.min(xs.length - 1, focusIdx + 1);
          else return;
          ev.preventDefault(); at(xs[focusIdx]);
        });
    });

    if (opts.tableEl) {
      const xsAll = Array.from(new Set(series.flatMap((s) => s.values.map((v) => v[0])))).sort();
      const rows = xsAll.map((xv) => [xType === "time" ? d3.timeFormat("%b %Y")(parse(xv)) : xv, ...series.map((s) => { const p = s.values.find((v) => v[0] === xv); return p && p[1] != null ? tipFmt0(opts)(p[1]) : ""; })]);
      table(opts.tableEl, [opts.xName || "Year", ...series.map((s) => s.name)], rows);
    }
  }
  const tipFmt0 = (opts) => opts.tipFmt || opts.yFmt || d3.format(",");

  // ---- Stacked area (absolute or share) ---------------------------------
  // opts: years, keys, data {key:[..]}, mode "abs"|"share", yFmt, legendEl, tableEl, unit
  function stackedArea(root, opts) {
    const colors = opts.keys.map((k, i) => color(i));
    legend(opts.legendEl, opts.keys.map((k, i) => ({ name: k, color: colors[i] })), "area");
    const rows = opts.years.map((yr, i) => {
      const r = { year: yr };
      const tot = d3.sum(opts.keys, (k) => opts.data[k][i]);
      opts.keys.forEach((k) => (r[k] = opts.mode === "share" ? (100 * opts.data[k][i]) / tot : opts.data[k][i]));
      return r;
    });
    const fmt = opts.mode === "share" ? (v) => v.toFixed(1) + "%" : (v) => v.toFixed(2) + " " + (opts.unit || "");
    responsive(root, (width) => {
      const m = { t: 12, r: 14, b: 28, l: 52 };
      const height = Math.max(280, Math.min(440, width * 0.5));
      const { g, tip, w, h } = frame(root, width, height, m);
      const x = d3.scaleLinear().domain(d3.extent(opts.years)).range([0, w]);
      const stack = d3.stack().keys(opts.keys)(rows);
      const y = d3.scaleLinear().domain([0, opts.mode === "share" ? 100 : d3.max(stack.at(-1), (d) => d[1])]).nice().range([h, 0]);
      g.append("g").call(d3.axisLeft(y).ticks(5).tickSize(-w).tickFormat(opts.mode === "share" ? (v) => v + "%" : d3.format(","))).call((a) => a.select(".domain").remove()).call((a) => a.selectAll("text").attr("x", -8));
      g.append("g").attr("transform", `translate(0,${h})`).call(d3.axisBottom(x).ticks(width < 560 ? 4 : 8).tickFormat(d3.format("d")).tickSizeOuter(0)).call((a) => a.selectAll(".tick line").remove());
      const area = d3.area().x((d) => x(d.data.year)).y0((d) => y(d[0])).y1((d) => y(d[1]));
      stack.forEach((layer, i) => {
        g.append("path").attr("d", area(layer)).attr("fill", colors[i]).attr("stroke", css("--surface")).attr("stroke-width", 1.5);
      });
      const cross = g.append("line").attr("class", "crosshair").attr("y1", 0).attr("y2", h).style("opacity", 0);
      let idx = rows.length - 1;
      const at = (i) => {
        const yr = opts.years[i];
        cross.attr("x1", x(yr)).attr("x2", x(yr)).style("opacity", 1);
        const list = opts.keys.map((k, j) => ({ label: k, value: fmt(rows[i][k]), color: colors[j] })).reverse();
        if (opts.mode !== "share") list.push({ label: "Total", value: fmt(d3.sum(opts.keys, (k) => rows[i][k])) });
        const s = root.clientWidth / width;
        showTip(root, tip, (x(yr) + m.l) * s, (h / 3 + m.t) * s, String(yr), list);
      };
      g.append("rect").attr("width", w).attr("height", h).attr("fill", "transparent").attr("tabindex", 0)
        .attr("aria-label", "Stacked chart. Use left and right arrow keys to read each year.")
        .on("pointermove", (ev) => { const [mx] = d3.pointer(ev); idx = d3.bisectCenter(opts.years, x.invert(mx)); at(idx); })
        .on("pointerleave blur", () => { cross.style("opacity", 0); hideTip(tip); })
        .on("focus", () => at(idx))
        .on("keydown", (ev) => { if (ev.key === "ArrowLeft") idx = Math.max(0, idx - 1); else if (ev.key === "ArrowRight") idx = Math.min(rows.length - 1, idx + 1); else return; ev.preventDefault(); at(idx); });
    });
    table(opts.tableEl, ["Year", ...opts.keys], rows.map((r) => [r.year, ...opts.keys.map((k) => fmt(r[k]))]));
  }

  // ---- Stacked vertical bars by year -------------------------------------
  // opts: years, keys, data {key:[..]}, colors?, fmt, legendEl, tableEl, onPick(year)
  function stackedBars(root, opts) {
    const colors = opts.colors || opts.keys.map((k, i) => color(i));
    legend(opts.legendEl, opts.keys.map((k, i) => ({ name: k, color: colors[i] })), "bar");
    const rows = opts.years.map((yr, i) => { const r = { year: yr }; opts.keys.forEach((k) => (r[k] = opts.data[k][i])); return r; });
    const fmt = opts.fmt || d3.format(",");
    responsive(root, (width) => {
      const m = { t: 12, r: 8, b: 28, l: 52 };
      const height = Math.max(260, Math.min(400, width * 0.45));
      const { g, tip, w, h } = frame(root, width, height, m);
      const x = d3.scaleBand().domain(opts.years).range([0, w]).paddingInner(0.18);
      const stack = d3.stack().keys(opts.keys)(rows);
      const y = d3.scaleLinear().domain([0, d3.max(stack.at(-1), (d) => d[1])]).nice().range([h, 0]);
      g.append("g").call(d3.axisLeft(y).ticks(5).tickSize(-w).tickFormat(d3.format(","))).call((a) => a.select(".domain").remove()).call((a) => a.selectAll("text").attr("x", -8));
      const every = Math.ceil(opts.years.length / (width < 560 ? 5 : 12));
      g.append("g").attr("transform", `translate(0,${h})`).call(d3.axisBottom(x).tickValues(opts.years.filter((d, i) => i % every === 0)).tickSizeOuter(0)).call((a) => a.selectAll(".tick line").remove());
      const gap = 1;
      stack.forEach((layer, i) => {
        g.append("g").selectAll("rect").data(layer).join("rect")
          .attr("x", (d) => x(d.data.year)).attr("width", x.bandwidth())
          .attr("y", (d) => y(d[1]) + (i < stack.length - 1 ? 0 : 0))
          .attr("height", (d) => Math.max(0, y(d[0]) - y(d[1]) - gap))
          .attr("fill", colors[i]).attr("rx", i === stack.length - 1 ? Math.min(3, x.bandwidth() / 3) : 0);
      });
      const hit = g.append("g").selectAll("rect").data(rows).join("rect")
        .attr("x", (d) => x(d.year) - (x.step() - x.bandwidth()) / 2).attr("width", x.step()).attr("y", 0).attr("height", h)
        .attr("fill", "transparent").attr("tabindex", 0).style("cursor", opts.onPick ? "pointer" : "default")
        .attr("aria-label", (d) => `${d.year}: ${opts.keys.map((k) => `${k} ${fmt(d[k])}`).join(", ")}`);
      const show = (ev, d) => {
        const s = root.clientWidth / width;
        const list = opts.keys.map((k, j) => ({ label: k, value: fmt(d[k]), color: colors[j] })).reverse();
        list.push({ label: "Total", value: fmt(d3.sum(opts.keys, (k) => d[k])) });
        showTip(root, tip, (x(d.year) + x.bandwidth() / 2 + m.l) * s, (y(d3.sum(opts.keys, (k) => d[k])) + m.t) * s, String(d.year) + (opts.onPick ? " (click to see this year)" : ""), list);
      };
      hit.on("pointerenter focus", show).on("pointerleave blur", () => hideTip(tip))
        .on("click", (ev, d) => opts.onPick && opts.onPick(d.year))
        .on("keydown", (ev, d) => { if (ev.key === "Enter" && opts.onPick) opts.onPick(d.year); });
    });
    table(opts.tableEl, ["Year", ...opts.keys, "Total"], rows.map((r) => [r.year, ...opts.keys.map((k) => fmt(r[k])), fmt(d3.sum(opts.keys, (k) => r[k]))]));
  }

  // ---- Horizontal bars (rankings) -----------------------------------------
  // opts: items [{label, value, color?, note?}], fmt, refValue?, refLabel?, tableEl, valueName
  function hbars(root, opts) {
    const fmt = opts.fmt || d3.format(",");
    responsive(root, (width) => {
      const rowH = 30;
      const m = { t: 6, r: 64, b: 6, l: Math.min(170, width * 0.36) };
      const height = m.t + m.b + rowH * opts.items.length;
      const { g, tip, w, h } = frame(root, width, height, m);
      const max = d3.max(opts.items, (d) => d.value);
      const x = d3.scaleLinear().domain([Math.min(0, d3.min(opts.items, (d) => d.value)), Math.max(0, max)]).nice().range([0, w]);
      const y = d3.scaleBand().domain(opts.items.map((d) => d.label)).range([0, h]).paddingInner(0.3);
      g.append("line").attr("class", "baseline").attr("x1", x(0)).attr("x2", x(0)).attr("y1", 0).attr("y2", h);
      const bars = g.selectAll("g.bar").data(opts.items).join("g").attr("class", "bar");
      bars.append("rect").attr("x", (d) => Math.min(x(0), x(d.value))).attr("y", (d) => y(d.label))
        .attr("width", (d) => Math.abs(x(d.value) - x(0))).attr("height", y.bandwidth()).attr("rx", 3)
        .attr("fill", (d) => d.color || color(0));
      bars.append("text").attr("x", -10).attr("y", (d) => y(d.label) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end")
        .style("fill", css("--ink")).style("font-size", "13px").text((d) => d.label);
      bars.append("text").attr("x", (d) => (d.value < 0 ? x(0) : x(d.value)) + 6).attr("y", (d) => y(d.label) + y.bandwidth() / 2).attr("dy", "0.35em")
        .style("font-size", "12.5px").style("fill", css("--ink")).text((d) => fmt(d.value));
      if (opts.refValue != null) {
        g.append("line").attr("x1", x(opts.refValue)).attr("x2", x(opts.refValue)).attr("y1", -4).attr("y2", h).attr("stroke", css("--ink-2")).attr("stroke-dasharray", "3 3");
      }
      bars.append("rect").attr("x", -m.l).attr("width", w + m.l + m.r).attr("y", (d) => y(d.label) - 4).attr("height", y.bandwidth() + 8)
        .attr("fill", "transparent").attr("tabindex", 0).attr("aria-label", (d) => `${d.label}: ${fmt(d.value)}`)
        .on("pointerenter focus", (ev, d) => {
          const s = root.clientWidth / width;
          showTip(root, tip, (x(d.value) + m.l) * s, (y(d.label) + m.t) * s, d.label, [{ label: opts.valueName || "Value", value: fmt(d.value) }].concat(d.note ? [{ label: d.note, value: "" }] : []));
        })
        .on("pointerleave blur", () => hideTip(tip));
    });
    table(opts.tableEl, [opts.labelName || "Name", opts.valueName || "Value"], opts.items.map((d) => [d.label, fmt(d.value)]));
  }

  // ---- Choropleth --------------------------------------------------------
  // opts: geo (FeatureCollection with properties.key), rows [{key, name, value}], fmt, legendTitle, onHover
  function choropleth(root, opts) {
    const fmt = opts.fmt || d3.format(",");
    const byKey = new Map(opts.rows.map((r) => [r.key, r]));
    responsive(root, (width) => {
      const height = Math.min(620, Math.max(360, width * 0.95));
      const m = { t: 0, r: 0, b: 0, l: 0 };
      const { svg, g, tip, w, h } = frame(root, width, height, m);
      const proj = d3.geoMercator().fitExtent([[8, 34], [w - 8, h - 8]], opts.geo);
      const path = d3.geoPath(proj);
      const vals = opts.rows.map((r) => r.value).sort(d3.ascending);
      const steps = ["--seq-0", "--seq-1", "--seq-2", "--seq-3", "--seq-4", "--seq-5"].map(css);
      const q = d3.scaleQuantile().domain(vals).range(steps);
      g.selectAll("path").data(opts.geo.features).join("path").attr("d", path)
        .attr("fill", (f) => { const r = byKey.get(f.properties.key); return r ? q(r.value) : css("--grid"); })
        .attr("stroke", css("--surface")).attr("stroke-width", 1).attr("tabindex", 0)
        .attr("aria-label", (f) => { const r = byKey.get(f.properties.key); return r ? `${r.name}: ${fmt(r.value)}` : f.properties.key; })
        .on("pointerenter focus", function (ev, f) {
          d3.select(this).attr("stroke", css("--ink")).attr("stroke-width", 2).raise();
          const r = byKey.get(f.properties.key); if (!r) return;
          const [cx, cy] = path.centroid(f); const s = root.clientWidth / width;
          showTip(root, tip, cx * s, cy * s, r.name, [{ label: opts.legendTitle, value: fmt(r.value) }].concat(r.extra || []));
        })
        .on("pointerleave blur", function () { d3.select(this).attr("stroke", css("--surface")).attr("stroke-width", 1); hideTip(tip); });
      // Legend: the quantile breaks, light to dark.
      const lg = svg.append("g").attr("transform", "translate(8,6)");
      const br = [vals[0], ...q.quantiles(), vals.at(-1)];
      const bw = Math.min(46, (w - 16) / steps.length);
      steps.forEach((c, i) => {
        lg.append("rect").attr("x", i * bw).attr("y", 0).attr("width", bw - 2).attr("height", 10).attr("fill", c).attr("rx", 2);
        lg.append("text").attr("x", i * bw).attr("y", 24).text(fmt(br[i]));
      });
      lg.append("text").attr("x", steps.length * bw + 4).attr("y", 24).text(fmt(br.at(-1)));
    });
  }

  window.Charts = { line, stackedArea, stackedBars, hbars, choropleth, legend, table, color, css };

  // ?embed shows just the main chart, for Datafolio and other sites.
  if (new URLSearchParams(location.search).has("embed")) document.documentElement.classList.add("embed-mode"), document.addEventListener("DOMContentLoaded", () => document.body.classList.add("embed"));
})();
