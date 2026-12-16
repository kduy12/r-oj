/* ==========================================================================
   R-OJ Browser Execution & Grading Engine powered by webR (WebAssembly)
   Runs R inside a Web Worker (ChannelType.PostMessage — zero COOP/COEP issues)
   ========================================================================== */

import { WebR, ChannelType } from "https://webr.r-wasm.org/latest/webr.mjs";

const TIDYVERSE_CORE = [
  "dplyr", "tidyr", "ggplot2", "readr", "stringr",
  "forcats", "purrr", "lubridate", "tibble"
];
const KNOWN_PACKAGES = new Set([...TIDYVERSE_CORE, "jsonlite", "rpart", "scales"]);

const encoder = new TextEncoder();
const decoder = new TextDecoder("utf-8");

function b64ToBytes(b64) {
  const bin = atob(b64);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) {
    bytes[i] = bin.charCodeAt(i);
  }
  return bytes;
}

function detectCodePackages(code) {
  const found = new Set();
  if (!code) return [];
  if (/\blibrary\s*\(\s*['"]?tidyverse['"]?\s*\)/.test(code)) {
    for (const p of TIDYVERSE_CORE) found.add(p);
  }
  const libRe = /\blibrary\s*\(\s*['"]?([A-Za-z0-9_.]+)['"]?\s*\)/g;
  let m;
  while ((m = libRe.exec(code)) !== null) {
    if (KNOWN_PACKAGES.has(m[1])) found.add(m[1]);
  }
  const nsRe = /\b([A-Za-z0-9_.]+)::/g;
  while ((m = nsRe.exec(code)) !== null) {
    if (KNOWN_PACKAGES.has(m[1])) found.add(m[1]);
  }
  return Array.from(found);
}

class WebRRunner {
  constructor() {
    this.webR = null;
    this.initPromise = null;
    this.installed = new Set();
    this.runCounter = 0;
    this.busy = false;
    this.statusListeners = new Set();
    this.currentStatus = { state: "idle", text: "Đang chuẩn bị webR..." };
  }

  onStatus(fn) {
    this.statusListeners.add(fn);
    fn(this.currentStatus);
    return () => this.statusListeners.delete(fn);
  }

  setStatus(state, text) {
    this.currentStatus = { state, text };
    for (const fn of this.statusListeners) {
      try { fn(this.currentStatus); } catch (_) {}
    }
  }

  async ensureDir(dirPath) {
    const parts = dirPath.split("/").filter(Boolean);
    let curr = "";
    for (const part of parts) {
      curr += "/" + part;
      try {
        await this.webR.FS.mkdir(curr);
      } catch (_) {
        // Already exists
      }
    }
  }

  async init(urls) {
    if (this.initPromise) return this.initPromise;
    this.initPromise = (async () => {
      this.setStatus("loading", "⏳ Đang tải webR WebAssembly (lần đầu ~10–15s)...");
      const webR = new WebR({ channelType: ChannelType.PostMessage });
      await webR.init();
      this.webR = webR;

      this.setStatus("loading", "📦 Đang nạp gói lõi (jsonlite) & bộ chấm R...");
      await webR.installPackages(["jsonlite"]);
      this.installed.add("jsonlite");

      await this.ensureDir("/roj");
      const [gradersText, harnessText] = await Promise.all([
        fetch(urls.gradersUrl).then((r) => {
          if (!r.ok) throw new Error("Không tải được graders.R");
          return r.text();
        }),
        fetch(urls.harnessUrl).then((r) => {
          if (!r.ok) throw new Error("Không tải được webr_harness.R");
          return r.text();
        })
      ]);

      await webR.FS.writeFile("/roj/graders.R", encoder.encode(gradersText));
      await webR.FS.writeFile("/roj/webr_harness.R", encoder.encode(harnessText));
      await webR.evalRVoid('source("/roj/graders.R"); source("/roj/webr_harness.R")');

      this.setStatus("ready", "🟢 webR sẵn sàng (chạy trên trình duyệt)");
      return webR;
    })().catch((err) => {
      this.initPromise = null;
      this.webR = null;
      this.setStatus("error", "🔴 Lỗi khởi tạo webR: " + err.message);
      throw err;
    });
    return this.initPromise;
  }

  async reset(urls) {
    if (this.webR) {
      try { this.webR.close(); } catch (_) {}
    }
    this.webR = null;
    this.initPromise = null;
    this.installed.clear();
    this.busy = false;
    return this.init(urls);
  }

  async ensurePackages(pkgList) {
    const missing = pkgList.filter((p) => KNOWN_PACKAGES.has(p) && !this.installed.has(p));
    if (missing.length === 0) return;

    this.setStatus("loading", `📦 Đang tải gói R (${missing.join(", ")})...`);
    // Install in one batch so webR resolves shared dependencies efficiently
    await this.webR.installPackages(missing);
    for (const p of missing) this.installed.add(p);
    this.setStatus("ready", "🟢 webR sẵn sàng");
  }

  async mountDatasetFiles(workDir, hiddenDir, datasetFiles) {
    if (!datasetFiles || datasetFiles.length === 0) return;
    for (const f of datasetFiles) {
      const targetPath = f.hidden
        ? `${hiddenDir}/${f.path.replace(/^hidden\//, "")}`
        : `${workDir}/${f.path}`;
      const parentDir = targetPath.substring(0, targetPath.lastIndexOf("/"));
      await this.ensureDir(parentDir);
      await this.webR.FS.writeFile(targetPath, b64ToBytes(f.b64));
    }
  }

  async execute({ code, mode, bundle, urls }) {
    if (!code || !code.trim()) {
      return { verdict: "RE", message: "Code nộp bài đang trống.", runtime_ms: 0, stdout: "", stderr: "", details: {}, images: [] };
    }
    if (this.busy) {
      return { verdict: "SE", message: "webR đang chạy một tác vụ khác, vui lòng đợi xong.", runtime_ms: 0, stdout: "", stderr: "", details: {}, images: [] };
    }

    this.busy = true;
    let shelter = null;
    try {
      await this.init(urls);

      // Merge required packages from problem bundle + user's current code
      const needed = Array.from(new Set([
        ...(bundle.required_packages || []),
        ...detectCodePackages(code)
      ]));
      await this.ensurePackages(needed);

      this.runCounter += 1;
      const runId = `run_${this.runCounter}`;
      const workDir = `/tmp/work_${runId}`;
      const metaDir = `/tmp/meta_${runId}`;
      const hiddenDir = `${metaDir}/hidden`;

      await this.ensureDir(workDir);
      await this.ensureDir(hiddenDir);
      await this.mountDatasetFiles(workDir, hiddenDir, bundle.dataset_files || []);

      const solutionPath = `${workDir}/solution.R`;
      const specPath = `${metaDir}/spec.json`;
      const checkerPath = bundle.checker_code ? `${metaDir}/checker.R` : "";
      const outPath = `${metaDir}/result.json`;

      await this.webR.FS.writeFile(solutionPath, encoder.encode(code));
      await this.webR.FS.writeFile(
        specPath,
        encoder.encode(JSON.stringify({
          grader_type: bundle.grader_type,
          grader_config: bundle.grader_config || {}
        }))
      );
      if (checkerPath) {
        await this.webR.FS.writeFile(checkerPath, encoder.encode(bundle.checker_code));
      }

      this.setStatus("running", mode === "submit" ? "⚡ Đang chấm bài trong webR..." : "▶ Đang chạy code R...");

      shelter = await new this.webR.Shelter();
      const timeoutMs = Math.max(10, Number(bundle.time_limit_sec || 15)) * 1000;
      const rCall = `.roj_run(${JSON.stringify(workDir)}, ${JSON.stringify(hiddenDir)}, ${JSON.stringify(specPath)}, ${JSON.stringify(solutionPath)}, ${JSON.stringify(checkerPath)}, ${JSON.stringify(mode)}, ${JSON.stringify(outPath)})`;

      const t0 = performance.now();
      let timedOut = false;
      let timerId = null;

      const execPromise = shelter.captureR(rCall, {
        withAutoprint: false,
        captureStreams: false,
        captureConditions: false,
        captureGraphics: {
          width: 740,
          height: 460,
          bg: "white"
        }
      });

      const timeoutPromise = new Promise((_, reject) => {
        timerId = setTimeout(() => {
          timedOut = true;
          reject(new Error("TLE"));
        }, timeoutMs);
      });

      let capture;
      try {
        capture = await Promise.race([execPromise, timeoutPromise]);
      } finally {
        clearTimeout(timerId);
      }

      if (timedOut) {
        // PostMessage worker cannot be interrupted mid-loop, so recreate it cleanly
        this.reset(urls).catch(() => {});
        return {
          verdict: "TLE",
          message: `Quá thời gian thực thi (${timeoutMs / 1000}s). Đã tự khởi động lại webR.`,
          runtime_ms: timeoutMs,
          stdout: "",
          stderr: "",
          details: {},
          images: []
        };
      }

      const wallMs = Math.round(performance.now() - t0);
      const rawBytes = await this.webR.FS.readFile(outPath);
      const res = JSON.parse(decoder.decode(rawBytes));

      // Cleanup VFS temp dirs asynchronously
      this.webR.evalRVoid(`unlink(c(${JSON.stringify(workDir)}, ${JSON.stringify(metaDir)}), recursive = TRUE)`).catch(() => {});

      this.setStatus("ready", "🟢 webR sẵn sàng");
      return {
        verdict: res.verdict || "SE",
        message: res.message || "",
        runtime_ms: typeof res.runtime_ms === "number" ? res.runtime_ms : wallMs,
        stdout: res.stdout || "",
        stderr: res.stderr || "",
        table_preview: res.table_preview || "",
        details: res.details && typeof res.details === "object" ? res.details : {},
        images: capture && Array.isArray(capture.images) ? capture.images : []
      };
    } catch (err) {
      if (err && err.message === "TLE") {
        this.reset(urls).catch(() => {});
        const limitSec = Math.max(10, Number(bundle.time_limit_sec || 15));
        return {
          verdict: "TLE",
          message: `Quá thời gian thực thi (${limitSec}s). webR đang được khởi động lại.`,
          runtime_ms: limitSec * 1000,
          stdout: "",
          stderr: "",
          details: {},
          images: []
        };
      }
      this.setStatus("error", "🔴 Lỗi webR");
      return {
        verdict: "SE",
        message: "Lỗi chạy webR trong trình duyệt: " + (err ? err.message : String(err)),
        runtime_ms: 0,
        stdout: "",
        stderr: "",
        details: {},
        images: []
      };
    } finally {
      if (shelter) {
        try { await shelter.purge(); } catch (_) {}
      }
      this.busy = false;
    }
  }
}

window.rojWebR = new WebRRunner();
