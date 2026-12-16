/* Theme toggle + Monaco Editor + Client-side webR Run/Submit controller */

(function () {
  const savedTheme = localStorage.getItem("roj_theme") || "dark";
  document.documentElement.setAttribute("data-theme", savedTheme);

  window.toggleROJTheme = function () {
    const curr = document.documentElement.getAttribute("data-theme") || "dark";
    const next = curr === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("roj_theme", next);
    if (window.monaco && window.rojEditor) {
      window.monaco.editor.setTheme(next === "dark" ? "vs-dark" : "vs");
    }
    const btn = document.getElementById("theme-toggle-btn");
    if (btn) btn.textContent = next === "dark" ? "☀️ Light" : "🌙 Dark";
  };

  document.addEventListener("DOMContentLoaded", function () {
    const btn = document.getElementById("theme-toggle-btn");
    if (btn) {
      const curr = document.documentElement.getAttribute("data-theme") || "dark";
      btn.textContent = curr === "dark" ? "☀️ Light" : "🌙 Dark";
    }
  });
})();

function initProblemEditor(config) {
  const storageKey = "roj_draft_" + config.slug;
  const savedDraft = localStorage.getItem(storageKey);
  const initialCode = savedDraft !== null ? savedDraft : (config.initialCode || config.starterCode || "");

  const container = document.getElementById("monaco-container");
  const fallback = document.getElementById("fallback-editor");
  const btnRun = document.getElementById("btn-run");
  const btnSubmit = document.getElementById("btn-submit");
  const btnReset = document.getElementById("btn-reset");
  const btnResetWebR = document.getElementById("btn-reset-webr");
  const webrPill = document.getElementById("webr-status-pill");
  const statusEl = document.getElementById("result-status");
  const bodyEl = document.getElementById("result-body");

  let getCode = () => fallback.value;
  let setCode = (val) => { fallback.value = val; };
  let bundlePromise = null;

  function fetchBundle() {
    if (!bundlePromise) {
      bundlePromise = fetch(config.bundleUrl).then(async (r) => {
        const d = await r.json();
        if (!r.ok) throw new Error(d.error || "Không tải được dữ liệu bài tập.");
        return d;
      });
    }
    return bundlePromise;
  }

  function waitForWebRModule(maxMs = 15000) {
    return new Promise((resolve, reject) => {
      if (window.rojWebR) return resolve(window.rojWebR);
      const t0 = Date.now();
      const iv = setInterval(() => {
        if (window.rojWebR) {
          clearInterval(iv);
          resolve(window.rojWebR);
        } else if (Date.now() - t0 > maxMs) {
          clearInterval(iv);
          reject(new Error("Không thể tải module webR từ CDN."));
        }
      }, 100);
    });
  }

  function updateWebRPill(st) {
    if (!webrPill) return;
    webrPill.textContent = st.text;
    webrPill.className = "badge " + (
      st.state === "ready" ? "badge-AC"
      : st.state === "error" ? "badge-RE"
      : "badge-info"
    );
  }

  // Kick off background webR initialization + bundle prefetch as soon as page opens
  waitForWebRModule()
    .then((runner) => {
      runner.onStatus(updateWebRPill);
      runner.init(config.webrUrls).then(() => fetchBundle()).then((bundle) => {
        // Pre-warm only lightweight packages if needed (jsonlite already loaded)
        if (bundle && bundle.required_packages && bundle.required_packages.length <= 2) {
          runner.ensurePackages(bundle.required_packages).catch(() => {});
        }
      }).catch(() => {});
    })
    .catch((err) => updateWebRPill({ state: "error", text: "🔴 " + err.message }));

  function activateFallback() {
    container.style.display = "none";
    fallback.style.display = "block";
    fallback.value = initialCode;
    fallback.addEventListener("input", () => localStorage.setItem(storageKey, fallback.value));
  }

  if (typeof window.require === "function") {
    try {
      window.require.config({
        paths: { vs: "https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.52.0/min/vs" }
      });
      window.require(["vs/editor/editor.main"], function () {
        const theme = (document.documentElement.getAttribute("data-theme") || "dark") === "dark" ? "vs-dark" : "vs";
        const editor = window.monaco.editor.create(container, {
          value: initialCode,
          language: "r",
          theme: theme,
          automaticLayout: true,
          minimap: { enabled: false },
          fontSize: 14,
          tabSize: 2,
          scrollBeyondLastLine: false,
          wordWrap: "on",
          padding: { top: 10, bottom: 10 }
        });
        window.rojEditor = editor;
        getCode = () => editor.getValue();
        setCode = (val) => editor.setValue(val);

        editor.onDidChangeModelContent(() => {
          localStorage.setItem(storageKey, editor.getValue());
        });

        editor.addCommand(window.monaco.KeyMod.CtrlCmd | window.monaco.KeyCode.Enter, () => runAction("run"));
        editor.addCommand(
          window.monaco.KeyMod.CtrlCmd | window.monaco.KeyMod.Shift | window.monaco.KeyCode.Enter,
          () => runAction("submit")
        );
      }, activateFallback);
    } catch (e) {
      activateFallback();
    }
  } else {
    activateFallback();
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function renderResult(data) {
    const v = data.verdict || "SE";
    const rt = typeof data.runtime_ms === "number" ? `${data.runtime_ms} ms` : "";
    statusEl.innerHTML = `<span class="badge badge-${escapeHtml(v)}">${escapeHtml(v)}</span> <span style="color:var(--text-muted);margin-left:6px;">${escapeHtml(rt)}</span>`;

    let html = `<div style="font-weight:600;margin-bottom:0.45rem;">${escapeHtml(data.message)}</div>`;

    // Placeholder container for live webR canvas plot(s)
    if (data.images && data.images.length > 0) {
      html += `<div id="webr-plot-host" style="margin:0.5rem 0;"></div>`;
    }

    const details = data.details || {};
    if (details.checks && typeof details.checks === "object") {
      html += `<div class="check-grid">`;
      for (const [k, ok] of Object.entries(details.checks)) {
        html += `<span class="badge ${ok ? "badge-AC" : "badge-RE"}">${ok ? "✓" : "✗"} ${escapeHtml(k)}</span>`;
      }
      html += `</div>`;
    }
    if (details.metrics && typeof details.metrics === "object") {
      html += `<div class="check-grid">`;
      for (const [k, val] of Object.entries(details.metrics)) {
        html += `<span class="badge badge-info">${escapeHtml(k)}: ${escapeHtml(val)}</span>`;
      }
      html += `</div>`;
    }

    if (data.stdout) {
      html += `<div style="font-size:0.8rem;color:var(--text-muted);margin-top:0.5rem;">STDOUT</div>`;
      html += `<pre class="console-pre">${escapeHtml(data.stdout)}</pre>`;
    }
    if (data.table_preview) {
      html += `<div style="font-size:0.8rem;color:var(--text-muted);margin-top:0.5rem;">XEM TRƯỚC BẢNG <code>ans</code> (tối đa 10 dòng đầu)</div>`;
      html += `<pre class="console-pre">${escapeHtml(data.table_preview)}</pre>`;
    }
    if (data.stderr) {
      html += `<div style="font-size:0.8rem;color:var(--warning);margin-top:0.5rem;">STDERR / MESSAGES</div>`;
      html += `<pre class="console-pre">${escapeHtml(data.stderr)}</pre>`;
    }
    if (details.env_vars && Object.keys(details.env_vars).length > 0) {
      const items = Object.entries(details.env_vars)
        .map(([k, info]) => `<code>${escapeHtml(k)}</code>: ${escapeHtml(info)}`)
        .join(" &nbsp;·&nbsp; ");
      html += `<div style="font-size:0.8rem;color:var(--text-muted);margin-top:0.5rem;">Biến đã tạo: ${items}</div>`;
    }
    if (data.submission_id) {
      html += `<div style="margin-top:0.5rem;font-size:0.82rem;"><a href="/submissions/${data.submission_id}">Xem chi tiết submission #${data.submission_id} →</a></div>`;
    }
    bodyEl.innerHTML = html;

    // Draw ImageBitmap(s) returned by webR onto <canvas>
    if (data.images && data.images.length > 0) {
      const host = document.getElementById("webr-plot-host");
      if (host) {
        const lastImg = data.images[data.images.length - 1];
        const canvas = document.createElement("canvas");
        canvas.className = "plot-preview";
        canvas.width = lastImg.width;
        canvas.height = lastImg.height;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(lastImg, 0, 0);
        host.appendChild(canvas);
      }
    }

    if (v === "AC" && data.reference_solution) {
      const refBox = document.getElementById("ref-solution-box");
      if (refBox) {
        refBox.style.display = "block";
        const codeEl = document.getElementById("ref-solution-code");
        if (codeEl) codeEl.textContent = data.reference_solution;
      }
      const solvedBadge = document.getElementById("solved-status-badge");
      if (solvedBadge) {
        solvedBadge.className = "badge badge-AC";
        solvedBadge.textContent = "✓ Đã giải (AC)";
      }
    }
  }

  async function runAction(mode) {
    btnRun.disabled = true;
    btnSubmit.disabled = true;
    statusEl.innerHTML = `<span class="badge badge-info">Đang chạy webR...</span>`;
    bodyEl.innerHTML = `<div style="color:var(--text-muted);">Đang chuẩn bị môi trường webR và thực thi code R (${mode === "submit" ? "chấm chính thức" : "chạy thử"})...</div>`;

    try {
      const [runner, bundle] = await Promise.all([waitForWebRModule(), fetchBundle()]);
      const code = getCode();
      const res = await runner.execute({
        code,
        mode,
        bundle,
        urls: config.webrUrls
      });

      if (mode === "submit") {
        statusEl.innerHTML = `<span class="badge badge-info">Đang lưu kết quả...</span>`;
        const saveResp = await fetch(config.submitUrl, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            code,
            verdict: res.verdict,
            message: res.message,
            details: res.details,
            runtime_ms: res.runtime_ms,
            stdout: res.stdout,
            stderr: res.stderr
          })
        });
        const saved = await saveResp.json();
        if (saveResp.ok) {
          res.submission_id = saved.submission_id;
          res.reference_solution = saved.reference_solution || "";
        }
      }

      renderResult(res);
    } catch (err) {
      renderResult({ verdict: "SE", message: "Lỗi thực thi: " + err.message });
    } finally {
      btnRun.disabled = false;
      btnSubmit.disabled = false;
    }
  }

  btnRun.addEventListener("click", () => runAction("run"));
  btnSubmit.addEventListener("click", () => runAction("submit"));
  btnReset.addEventListener("click", () => {
    if (confirm("Khôi phục code khởi tạo ban đầu?")) {
      localStorage.removeItem(storageKey);
      setCode(config.starterCode || "");
    }
  });
  if (btnResetWebR) {
    btnResetWebR.addEventListener("click", async () => {
      btnResetWebR.disabled = true;
      try {
        const runner = await waitForWebRModule();
        await runner.reset(config.webrUrls);
      } finally {
        btnResetWebR.disabled = false;
      }
    });
  }
}
