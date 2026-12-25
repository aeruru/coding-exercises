#[path = "../../../../../runner.rs"]
mod runner;

fn part1(_data: &str) -> String {
    // TODO
    "Not implemented".to_string()
}

fn part2(_data: &str) -> String {
    // TODO
    "Not implemented".to_string()
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    runner::run(env!("CARGO_MANIFEST_DIR"), part1, part2)
}
