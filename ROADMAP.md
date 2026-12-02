# Rust Roadmap — tailored

Built from what's on this machine: Go backends (IPLocation, labratory-backend-go), TS/Node bots
(TelegramInbox, OfficeGossip), PHP/Laravel (Herd), Flutter/Dart, Godot games, Blender/Krita MCP
tooling, Claude Code plugins. Rust 1.93 + clippy + rust-analyzer already installed.

Strategy: skip "what is a variable". Map Rust onto Go/TS you already know, spend the time on
what's actually new: ownership, borrowing, lifetimes, traits, enums/pattern matching, async.

---

## Phase 0 — Setup (1 evening)
- [ ] `rustup update`, `rustup component add rust-src`
- [ ] Editor: rust-analyzer + "check on save" running `clippy`
- [ ] `cargo new hello && cargo run`, `cargo test`, `cargo fmt`, `cargo clippy -- -W clippy::pedantic`
- [ ] Bookmark: https://doc.rust-lang.org/std/ (you'll live here), https://docs.rs, https://play.rust-lang.org
- [ ] Install `bacon` (`cargo install bacon`) — continuous check/test watcher

## Phase 1 — Core language (2–3 weeks)
Primary text: **The Rust Book** (https://doc.rust-lang.org/book/) ch. 1–11.
Parallel drills: **Rustlings** (`cargo install rustlings && rustlings init`).

- [ ] Ch 3: types, `let` vs `let mut`, shadowing, expressions vs statements
- [ ] **Ch 4: Ownership** ← the big one. Read twice. Go has GC, TS has GC — this is the new mental model
  - move vs copy, `Clone`, `&T` vs `&mut T`, one-writer-OR-many-readers rule
  - `String` vs `&str` (like Go `[]byte` vs string view; TS has nothing similar)
- [ ] Ch 5: structs + `impl` (≈ Go structs + methods with receivers)
- [ ] **Ch 6: enums + `match`** (Dart sealed classes / TS discriminated unions, but enforced exhaustively)
- [ ] Ch 7: modules, crates, `pub`, `use` (≈ Go packages, stricter)
- [ ] Ch 8: `Vec`, `String`, `HashMap`
- [ ] **Ch 9: errors** — `Result<T, E>`, `?` operator. Go mapping: `if err != nil { return err }` == `?`
- [ ] Ch 10: generics, **traits** (≈ Go interfaces but explicit `impl`), **lifetimes** (first pass, don't panic)
- [ ] Ch 11: tests (`#[test]`, `#[cfg(test)]` modules, `cargo test`)

Checkpoint mini-projects:
- [ ] `wc` clone (read file, count lines/words/bytes)
- [ ] Guessing game from ch. 2, then add a high-score file
- [ ] Port one small Go util from IPLocation to Rust (e.g. IP range parser) — compare line by line

## Phase 2 — Idiomatic Rust (2–3 weeks)
Book ch. 12–17 + **Rust by Example** (https://doc.rust-lang.org/rust-by-example/) for quick lookups.

- [ ] Ch 12: CLI project (minigrep) — do it, don't just read
- [ ] Ch 13: closures + **iterators** (`map/filter/fold/collect`) — replaces most for-loops
- [ ] Ch 15: smart pointers: `Box`, `Rc`, `RefCell`, `Arc`, `Mutex` — know when each is needed
- [ ] Ch 16: threads, channels (`std::sync::mpsc`) — map to goroutines + channels
- [ ] Ch 18: trait objects `dyn Trait` vs generics `impl Trait`
- [ ] Ch 19–20: patterns everywhere (`if let`, `let else`, `while let`), advanced features
- [ ] Ch 21: final project, multithreaded web server
- [ ] Error crates: `thiserror` (libraries), `anyhow` (apps)
- [ ] Serde: `serde` + `serde_json` — derive Serialize/Deserialize (≈ Go struct tags)
- [ ] CLI: `clap` with derive API

Project:
- [ ] **CLI for your own workflow** — e.g. a `wr` tool that reads Claude session JSONL from
      `~/.claude/projects/*` and sums time per project (overlaps your /workreport skill). Uses
      clap + serde_json + walkdir + chrono. Real data, real value.

## Phase 3 — Async + backend (3–4 weeks)
You build Go APIs — this is where Rust pays off for you.

- [ ] Book ch 17: async/await fundamentals
- [ ] **Async Book** (https://rust-lang.github.io/async-book/) — futures, `async/await`, why `Send` matters
- [ ] **Tokio tutorial** (https://tokio.rs/tokio/tutorial) — build mini-redis, start to finish
- [ ] `reqwest` — HTTP client
- [ ] **`axum`** — web framework (closest to Go chi/gin style; extractors instead of `r *http.Request`)
- [ ] `sqlx` — compile-time checked SQL (Postgres/MySQL/SQLite)
- [ ] `tracing` + `tracing-subscriber` — logging
- [ ] `tower` middleware basics (timeouts, CORS, rate limit)
- [ ] Config: `dotenvy` / `figment`

Projects (pick one, finish it):
- [ ] **Rewrite IPLocation API in axum + sqlx.** Benchmark vs Go with `oha` or `wrk`. Compare memory.
- [ ] **TelegramInbox in Rust** with `teloxide` — same features as the Node version
- [ ] ExpenseTracker REST API (axum + sqlx + SQLite)

## Phase 4 — Deep understanding (ongoing, 4+ weeks)
- [ ] **Lifetimes properly**: "Common Rust Lifetime Misconceptions" (pretzelhammer, GitHub)
- [ ] **Rust for Rustaceans** — Jon Gjengset (book). Best intermediate→advanced book
- [ ] Jon Gjengset "Crust of Rust" YouTube series (iterators, lifetimes, smart pointers, channels, atomics)
- [ ] Trait deep dive: `From/Into`, `AsRef`, `Deref`, `Display`, `Iterator`, `IntoIterator`, `Default`
- [ ] Macros: `macro_rules!` first, proc macros later
- [ ] `unsafe` + **The Rustonomicon** (read, don't write much unsafe)
- [ ] Concurrency: **Rust Atomics and Locks** — Mara Bos (free online)
- [ ] Performance: `cargo bench` / `criterion`, `cargo flamegraph`
- [ ] Testing extras: `proptest`, `insta` snapshots, `cargo-nextest`
- [ ] Workspaces (multi-crate repos), features, `cargo-deny` (already installed)

## Phase 5 — Specialize, matched to your interests
Pick tracks that fit stuff you already do:

**Tooling / MCP / Claude plugins**
- [ ] Build an MCP server in Rust with `rmcp` (official Rust MCP SDK) — e.g. port krita-mcp
- [ ] Single static binary distribution: `cargo build --release`, `cross` / `cargo-zigbuild`

**Games (you use Godot)**
- [ ] **godot-rust (`gdext`)** — write Godot 4 nodes in Rust: https://godot-rust.github.io/book/
- [ ] **Bevy** engine (ECS) — make a small 2D game
- [ ] `macroquad` for quick 2D prototypes

**Mobile (you use Flutter)**
- [ ] **`flutter_rust_bridge`** — call Rust core from Flutter app

**Web/frontend**
- [ ] WebAssembly: `wasm-bindgen` + `wasm-pack`, call from a TS project
- [ ] Leptos or Dioxus (full-stack Rust UI) — optional

**Desktop**
- [ ] **Tauri** — desktop app with TS frontend + Rust backend (ClaudeManager would fit)

**Systems**
- [ ] Build a TCP chat server with tokio
- [ ] CHIP-8 emulator (classic Rust learning project)

---

## Practice sources (use throughout)
- Rustlings — small fix-the-code drills
- **Exercism Rust track** (https://exercism.org/tracks/rust) — mentor feedback
- Advent of Code past years in Rust
- **Comprehensive Rust** (Google, https://google.github.io/comprehensive-rust/) — fast course, good for experienced devs
- "Rust for Go developers" / "Rust for TypeScript devs" comparison articles — skim once
- Read real code: `ripgrep`, `axum` examples folder, `tokio` mini-redis

## Cheat map: your languages → Rust
| You know | Rust |
|---|---|
| Go `error` + `if err != nil` | `Result<T,E>` + `?` |
| Go interface (implicit) | trait (explicit `impl Trait for T`) |
| Go goroutine + channel | `tokio::spawn` + `tokio::sync::mpsc` |
| Go `nil` | `Option<T>` (no null) |
| Go struct tags (json) | `#[derive(Serialize, Deserialize)]` + `#[serde(...)]` |
| TS union / Dart sealed class | `enum` with data + `match` |
| TS `Promise` / `async` | `Future` + `async` (lazy! needs runtime: tokio) |
| npm / pub / composer | cargo + crates.io |
| Dart `late` / nullable | `Option<T>`, `OnceCell`/`LazyLock` |

## Suggested weekly rhythm
- 4 days: 45–60 min reading/drills
- Weekend: 2–3 h on the current phase project
- After each phase: write one note in this folder: what confused you, how it clicked

## Timeline (part-time, realistic)
| Phase | Weeks |
|---|---|
| 0–1 Core | 3 |
| 2 Idiomatic | 3 |
| 3 Async/backend | 4 |
| 4 Deep | ongoing |
| 5 Specialize | after ~10 weeks |
