#[path = "../../../../../timing.rs"]
mod timing;

use timing::time_solution;
use std::{env, fs, io, path::PathBuf};

fn part1(_data: &str) -> String {
    // TODO
    "Not implemented".to_string()
}

fn part2(_data: &str) -> String {
    // TODO
    "Not implemented".to_string()
}

fn main() -> io::Result<()> {
    let path = env::args_os()
        .nth(1)
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../sample.txt"));
    let data = fs::read_to_string(path)?;
    println!("Part 1: {}", time_solution(part1, &data));
    println!("Part 2: {}", time_solution(part2, &data));
    Ok(())
}
