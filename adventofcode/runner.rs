#[path = "timing.rs"]
mod timing;

use self::timing::time_solution;
use serde::Deserialize;
use std::{env, error::Error, fmt::Display, fs, path::PathBuf};

#[derive(Deserialize)]
struct Input {
    samples: Vec<Sample>,
}

#[derive(Deserialize)]
struct Sample {
    name: String,
    part: u8,
    data: String,
    answer: Option<Answer>,
}

#[derive(Deserialize)]
#[serde(untagged)]
enum Answer {
    Number(i64),
    Text(String),
}

pub fn run<A: Display, B: Display>(
    project_dir: &str,
    part1: fn(&str) -> A,
    part2: fn(&str) -> B,
) -> Result<(), Box<dyn Error>> {
    let mut args = env::args_os().skip(1);
    let path = args
        .next()
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from(project_dir).join("../../sample.toml"));
    let second_path = args.next();
    if args.next().is_some() {
        return Err("Usage: cargo run -- [input1 [input2]]".into());
    }

    let text = fs::read_to_string(&path)?;
    if second_path.is_some() || path.extension().and_then(|ext| ext.to_str()) != Some("toml") {
        let text2 = second_path.map(fs::read_to_string).transpose()?;
        println!("Part 1: {}", time_solution(part1, &text));
        println!("Part 2: {}", time_solution(part2, text2.as_deref().unwrap_or(&text)));
        return Ok(());
    }

    let input: Input = toml::from_str(&text)?;
    let mut failed = false;
    for Sample { name, part, data, answer } in input.samples {
        println!("{name} (Part {part})");
        let result = match part {
            1 => time_solution(part1, &data).to_string(),
            2 => time_solution(part2, &data).to_string(),
            _ => return Err(format!("{name}: part must be 1 or 2").into()),
        };
        println!("Answer: {result}");
        if let Some(answer) = answer {
            let expected = match answer {
                Answer::Number(n) => n.to_string(),
                Answer::Text(s) => s,
            };
            if result == expected {
                println!("PASS");
            } else {
                println!("FAIL - expected {expected:?}, got {result:?}");
                failed = true;
            }
        }
    }
    if failed {
        return Err("One or more samples failed".into());
    }
    Ok(())
}
