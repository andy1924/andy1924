<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/editorial/cover-light.svg">
  <img src="assets/editorial/cover-dark.svg" width="100%" alt="Arnav Deshpande — curiosity, put to work. AI systems and thoughtful software, with an illustrated notebook desk. Mumbai, India. Selected work, December 2026.">
</picture>

# Arnav Deshpande

**Computer Engineering at NMIMS, Mumbai · AI, backend & product engineering**

I build software around things I'm curious about: how AI finds the right information, how to evaluate its answers, and how a small app can make an everyday interaction feel better. Python is home; recent projects have taken me into native macOS, Android TV, and React Native.

[Selected work](#selected-work) · [Open source](#open-source) · [Research & earlier work](#research--earlier-work) · [Email](mailto:deshpandearnavn@gmail.com) · [LinkedIn](https://www.linkedin.com/in/arnav-deshpande-35251b202/)

## Selected work

Recent projects, from desktop experiments to applied AI.

<h3><a href="https://github.com/andy1924/notch-player">Notch Player ↗</a></h3>
<p><a href="https://github.com/andy1924/notch-player"><picture><source media="(prefers-color-scheme: light)" srcset="assets/editorial/notch-light.svg"><img src="assets/editorial/notch-dark.svg" width="100%" alt="Notch Player: an illustrated music island and vinyl record."></picture></a></p>
<p>Spotify and Apple Music in the MacBook notch. Playback controls, a lock-screen record, desktop players, and a listening-time widget.</p>
<p><code>macOS</code> <code>Music</code> <code>Desktop</code></p>
<p><a href="https://github.com/andy1924/notch-player#quick-start">Build & try it</a> · <a href="https://github.com/andy1924/notch-player#compatibility">Compatibility</a></p>
<h3><a href="https://github.com/andy1924/bravia-tv-launcher">BRAVIA TV Launcher ↗</a></h3>
<p><a href="https://github.com/andy1924/bravia-tv-launcher"><picture><source media="(prefers-color-scheme: light)" srcset="assets/editorial/bravia-light.svg"><img src="assets/editorial/bravia-dark.svg" width="100%" alt="BRAVIA TV Launcher: an illustrated scenic clock, five-app dock, and remote."></picture></a></p>
<p>A quieter home screen for Sony BRAVIA and Google TV: a five-app dock, deliberate focus motion, and a clock screensaver.</p>
<p><code>Android TV</code> <code>D-pad UI</code></p>
<p><a href="https://github.com/andy1924/bravia-tv-launcher#build-from-source">Build & preview</a> · <a href="https://github.com/andy1924/bravia-tv-launcher#compatibility">Device checks</a></p>
<h3><a href="https://github.com/andy1924/khetify">Khetify ↗</a></h3>
<p><a href="https://github.com/andy1924/khetify"><picture><source media="(prefers-color-scheme: light)" srcset="assets/editorial/khetify-light.svg"><img src="assets/editorial/khetify-dark.svg" width="100%" alt="Khetify: an illustrated farming app with a satellite field outline."></picture></a></p>
<p>A farming-app MVP connecting farm planning with dated satellite imagery, NDVI, weather inputs, and AI-assisted plant-photo assessment.</p>
<p><code>React Native</code> <code>Expo</code> <code>TypeScript</code></p>
<p><a href="https://github.com/andy1924/khetify#run-on-android">Run on Android</a> · <a href="https://github.com/andy1924/khetify#ict-ai-integrations-and-limits">Integrations & limits</a></p>
<h3><a href="https://github.com/andy1924/kintsugi">Kintsugi ↗</a></h3>
<p><a href="https://github.com/andy1924/kintsugi"><picture><source media="(prefers-color-scheme: light)" srcset="assets/editorial/kintsugi-light.svg"><img src="assets/editorial/kintsugi-dark.svg" width="100%" alt="Kintsugi: an illustrated textile repair with copper stitching and a needle."></picture></a></p>
<p>A visible-mending studio: photo-based damage assessment, segmentation, printable repair guides, and workflows for finding a maker.</p>
<p><code>React</code> <code>FastAPI</code> <code>Computer vision</code></p>
<p><a href="https://github.com/andy1924/kintsugi#run-locally">Run the studio</a> · <a href="https://github.com/andy1924/kintsugi#models">How it works</a></p>

## Open source

Recently, I've been working on telemetry, structured-output evaluation, and documentation. A few upstream pull requests:

- **[OpenTelemetry Kotlin](https://github.com/open-telemetry/opentelemetry-kotlin/pulls?q=is%3Apr+author%3Aandy1924)** — [entity merging](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1745), [resettable in-memory exporters](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1724), and [JVM diagnostics](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1660).
- **[AWS Labs · Stickler](https://github.com/awslabs/stickler)** — [boolean handling in the numeric comparator](https://github.com/awslabs/stickler/pull/534) and [corrected evaluation examples](https://github.com/awslabs/stickler/pull/550).
- **[KubeArmor](https://github.com/kubearmor/KubeArmor/pull/2986)** — Elasticsearch adapter configuration documentation.
- **[Sprig](https://github.com/Masterminds/sprig/pull/499)** — clearer Go template date-duration documentation.

## Research & earlier work

**[CARRICK](https://github.com/andy1924/CARRICK)** · Python, SQLite, RAG<br>
Field reports become traceable schedule-update proposals, with planner review before export. Supports XER/CSV schedules and optional AI-assisted activity matching.

**[Graph-RAG](https://github.com/andy1924/Graph-RAG)** · Python, Neo4j, ChromaDB<br>
Research I co-authored comparing multimodal, graph-based retrieval with a chunk-based baseline. We evaluated answer quality, hallucinations, and response time.

**[UdyogSaarthi](https://github.com/andy1924/UdyogSaarthi)** · FastAPI, PostgreSQL / PostGIS, React, Celery<br>
A team build helping rural entrepreneurs explore feasibility, finances, compliance, and project reports in multiple languages.

**[AtlasAI](https://github.com/andy1924/AtlasAI)** · LangGraph, retrieval memory, forecasting<br>
A logistics prototype where I led the AI/ML work. The fleet dashboard uses simulated vessel positions.

**[The First Six Overs](https://github.com/andy1924/The-First-Six-Overs)** · R, Cricsheet, hypothesis testing<br>
An analysis of ball-by-ball data from 1,227 IPL matches: what the toss, runs, and early wickets tell us.

<details>
<summary><strong>Research notes & validation</strong></summary>

### Graph-RAG benchmark

| Metric | GraphRAG | Chunk-based baseline |
| --- | ---: | ---: |
| Hallucination rate | 0.33% | 2.04% |
| Mean response time | 6.00 s | 4.02 s |
| Semantic similarity | 0.5881 | 0.8308 |

In this run, GraphRAG hallucinated less, but took longer and scored lower on semantic similarity. Results depend on the corpus, metric definitions, and evaluation setup. The two pipelines define retrieval F1 differently, so those F1 scores aren't directly comparable.

[Results & limitations](https://github.com/andy1924/Graph-RAG#current-results-snapshot-repository-json) · [Benchmark data](https://github.com/andy1924/Graph-RAG/blob/main/results/visual_output/tab1_aggregate_metrics.csv)

### CARRICK export checks

Updated XER output passes a parser round trip. Independent import into Oracle P6 remains an external acceptance check. [Export checks & tests](https://github.com/andy1924/CARRICK/tree/main/tests).

### Recent project maturity

Notch Player currently builds from source; lock-screen behavior varies by macOS version. BRAVIA's redesigned focus motion still needs TV testing. Khetify is a demo with a mix of live integrations and local fixtures. Kintsugi's photo assessment requires review; physical scale needs a user measurement.

</details>

---

Away from the keyboard: **badminton, lifting, treks, beach days, F1, and music.**

I'm looking for opportunities in **AI, backend, and full-stack engineering**. Have something worth building? **[Let's talk ↗](mailto:deshpandearnavn@gmail.com)**

<sub>Last refreshed · December 2026</sub>
