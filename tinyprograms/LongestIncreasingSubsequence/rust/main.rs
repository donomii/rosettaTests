// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn longest_increasing_subsequence(values: &[i64]) -> usize {
    let mut lengths = vec![1; values.len()];
    let mut best = 0;
    for (i, &value) in values.iter().enumerate() {
        for j in 0..i {
            if values[j] < value {
                lengths[i] = lengths[i].max(lengths[j] + 1);
            }
        }
        best = best.max(lengths[i]);
    }
    best
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().collect();
    if args.len() != 2 {
        return Err("usage: main INPUT_FILE".into());
    }
    let text = std::fs::read_to_string(&args[1])?;
    let values = text
        .split_whitespace()
        .map(str::parse::<i64>)
        .collect::<Result<Vec<_>, _>>()?;
    writeln!(
        io::stdout().lock(),
        "{}",
        longest_increasing_subsequence(&values)
    )?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
