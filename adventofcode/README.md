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

## Running samples

Days 1 and 2 use text files. Starting on Day 3, edit the day's shared
`sample.toml`. Copy a block for each example, set `part` to 1 or 2, and paste
the input between the triple single quotes. No indentation or escaping is
needed. Spaces and blank lines inside the input count.

```toml
[[samples]]
name = "Small grid"
part = 1
answer = 4
data = '''
#.#
...
#.#
'''

[[samples]]
name = "Single row"
part = 2
data = '''
#.#
'''
```

Add an optional `answer` to check a sample. Use an integer like `4` or a
string like `"004"`. Both runners compare the displayed answer exactly,
including spaces and leading zeros. A match prints `PASS`. A mismatch prints
`FAIL` with the expected and actual answers. All samples run before the
program exits with a nonzero status if any check failed. Leave out `answer`
to just print the result and time.

Run without arguments to try every sample in order. To test the same input
on both parts, include one block per part. The shared runners
([Python](runner.py) and [Rust](runner.rs)) also accept another `.toml` file
or a plain text file like `input.txt` that runs both parts. Cargo downloads
`serde` and `toml` on the first build.

## Comparing times

The starters print the time in milliseconds before each answer. The shared
helpers in [timing.py](timing.py) and [timing.rs](timing.rs) time one call,
including any printing inside your solution. Reading the file happens first.
To compare approaches, use the same input and computer, run each a few times,
and leave out debug prints. For optimized Rust builds, use `cargo run --release`.

## Python

Install [Python 3.11 or newer](https://www.python.org/downloads/) and open a new terminal.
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

To learn the basics of Rust, look through the [Rust by Example pages]
(https://doc.rust-lang.org/rust-by-example) from Hello World to Flow of 
Control

## Personal input

Save the puzzle input generated for you as `input.txt` next to `main.py` or 
`Cargo.toml`.
You can also create a `debug.txt` that is ignored to test your implementation.

From your project folder, run the command for your language.

```sh
python main.py input.txt
cargo run -- input.txt
```

Starting on Day 3, pass two files to use different inputs. The runner reads
both as plain text, using the first for Part 1 and the second for Part 2.

```sh
python main.py input1.txt input2.txt
cargo run -- input1.txt input2.txt
```

You can also pass paths to files elsewhere to reuse them across both languages.

## Working together on main

We all push directly to `main`. Use `git pull --rebase` to replay your
unpublished commits on top of everyone else's latest work. That keeps the
history linear without creating a merge commit. Never force-push to `main`.

### Before you start

Run these commands from the repository root. If `git status` shows unfinished
work, commit it or stash it before switching branches or pulling.

```sh
git status
git switch main
git pull --rebase origin main
```

### When you're ready to share

Run your code, then stage just your folder. Replace the day, language, name,
and commit message in this example. Check the staged changes before committing.

```sh
git add adventofcode/2026/day01/python/winry
git diff --cached
git commit -m "Winry: complete day 1 part 1 in Python"
git pull --rebase origin main
git push origin main
```

If someone pushes between your pull and push, Git may reject your push as
non-fast-forward. Repeat the last two commands. Your commit is still local.

### If a rebase stops for conflicts

1. Run `git status` to find the conflicting files.
2. Open each file, combine the changes you want to keep, and remove the
   `<<<<<<<`, `=======`, and `>>>>>>>` marker lines.
3. Run `git add path/to/file` for each resolved file, then `git rebase --continue`.
4. Repeat if Git stops again. Once the rebase finishes, rerun your code and
   run `git push origin main`.

If you're unsure how to combine changes, run `git rebase --abort` to return
to your pre-rebase state and check with the person who edited the same file.
