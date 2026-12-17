# [Advent of Code 2026](https://adventofcode.com/2026)

Pick a day on the calendar, then open your folder under that day's language.
For [Day 1](https://adventofcode.com/2026/day/1), the layout is

```text
2026/day01/
  sample.txt
  python/
    aerry/main.py
    cody/main.py
    winry/main.py
  rust/
    aerry/
      Cargo.toml
      src/main.rs
    cody/
    winry/
```

Each Rust folder has its own Cargo project. All six programs read the same
public example from the day's puzzle page. Fill in `part1` and `part2` in
your own file. Both receive the entire input as text, including line breaks.
The starters print `Not implemented` until you change them.

## Python

Install [Python 3](https://www.python.org/downloads/) and open a new terminal.
No extra packages are needed. On Windows, try `py` if `python` is unavailable.
On macOS or Linux, use `python3` if needed.

From the repository root, replace `day01` and `aerry` with your day and name.

```sh
python --version
cd adventofcode/2026/day01/python/aerry
python main.py
```

## Rust

Install [Rust with rustup](https://rustup.rs/) using the default stable toolchain.
On Windows, follow any prompts to install the Visual Studio C++ build tools.
Open a new terminal at the repository root. Cargo builds and runs your program.

```sh
rustc --version
cargo --version
cd adventofcode/2026/day01/rust/aerry
cargo run
```

## Personal input

Save your own puzzle input as `input.txt` next to `main.py` or `Cargo.toml`.
Git ignores that filename. Keep the shared `sample.txt` for the public example.
From your project folder, run the command for your language.

```sh
python main.py input.txt
cargo run -- input.txt
```

You can also pass a path to another file to reuse it across both languages.
