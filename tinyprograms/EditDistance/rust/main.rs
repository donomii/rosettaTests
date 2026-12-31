// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn distance(left: &str, right: &str) -> usize {
    let (left, right) = if left.chars().count() < right.chars().count() {
        (right, left)
    } else {
        (left, right)
    };
    let right: Vec<_> = right.chars().collect();
    let mut previous: Vec<_> = (0..=right.len()).collect();
    let mut current = vec![0; right.len() + 1];
    for (i, a) in left.chars().enumerate() {
        current[0] = i + 1;
        for (j, &b) in right.iter().enumerate() {
            let cost = usize::from(a != b);
            current[j + 1] = (previous[j + 1] + 1)
                .min(current[j] + 1)
                .min(previous[j] + cost);
        }
        std::mem::swap(&mut previous, &mut current);
    }
    previous[right.len()]
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().collect();
    if args.len() != 2 {
        return Err("usage: main INPUT_FILE".into());
    }
    let text = std::fs::read_to_string(&args[1])?;
    let mut lines: Vec<_> = text.split('\n').collect();
    if lines.len() == 3 && lines[2].is_empty() {
        lines.pop();
    }
    if lines.len() != 2 {
        return Err("input must contain exactly two LF-separated strings".into());
    }
    let mut out = io::stdout().lock();
    writeln!(out, "{}", distance(lines[0], lines[1]))?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
