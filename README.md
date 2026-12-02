# Learn Rust

Personal Rust learning repo. Plan: [ROADMAP.md](ROADMAP.md).

**Tracker + phone downloads (EPUB/PDF): https://ashkan4472.github.io/learn-rust/**

The tracker's steps live in [site/plan.json](site/plan.json); chapters come from each book's `SUMMARY.md`. Edit the plan, push, and the site rebuilds.

## Books (git submodules under `books/`, read on phone via these links)

| Phase | Book | Start here |
|---|---|---|
| 1–2 | The Rust Book | [SUMMARY](https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/src/SUMMARY.md) |
| 1–2 | Rust by Example | [SUMMARY](https://github.com/rust-lang/rust-by-example/blob/dcc14f912bf8790792a2df082eddc82ab2539229/src/SUMMARY.md) |
| 1–2 | Comprehensive Rust (Google) | [SUMMARY](https://github.com/google/comprehensive-rust/blob/3364373ed38ee9f1c9211642f8690cab028450d0/src/SUMMARY.md) |
| 2 | Command Line Apps in Rust | [SUMMARY](https://github.com/rust-cli/book/blob/8129195ffc69d50d2dbc3692c082bccae1048425/src/SUMMARY.md) |
| 3 | Async Book | [SUMMARY](https://github.com/rust-lang/async-book/blob/840327a2e8ea30644b2a6c8940d467183a17c43d/src/SUMMARY.md) |
| 3 | Tokio Tutorial | [index](https://github.com/tokio-rs/website/blob/71cdb3858fbb943843e8cf0e8baf547fe22180f7/content/tokio/tutorial/index.md) |
| 4 | Common Rust Lifetime Misconceptions | [post](https://github.com/pretzelhammer/rust-blog/blob/3d33acbb0dc199a073802d9f19ee7da4ee1bcac9/posts/common-rust-lifetime-misconceptions.md) |
| 4 | The Rustonomicon | [SUMMARY](https://github.com/rust-lang/nomicon/blob/b0bb569883a3e65ab19d4f1adf1b8dbc1629d0a6/src/SUMMARY.md) |
| 5 | godot-rust (gdext) Book | [SUMMARY](https://github.com/godot-rust/book/blob/3ba79f7c3cd2cc0d564f47acab031115a5a180be/src/SUMMARY.md) |

Not on GitHub (read online): [Rust Atomics and Locks](https://marabos.nl/atomics/) (free), *Rust for Rustaceans* (paid).

## Setup on a new machine

```sh
git clone --recurse-submodules --shallow-submodules git@github.com:Ashkan4472/learn-rust.git
# update books later:
git submodule update --remote --depth 1
```

To read a book with its local search and sidebar: `cargo install mdbook`, then `mdbook serve books/book --open`.
