// SPDX-License-Identifier: MIT
use std::collections::HashMap;
use std::error::Error;
use std::io::{self, Write};

fn anagram(left: &str, right: &str) -> bool {
    if left.len() != right.len() {
        return false;
    }
    let mut counts = HashMap::new();
    for character in left.chars() {
        *counts.entry(character).or_insert(0usize) += 1;
    }
    for character in right.chars() {
        let Some(count) = counts.get_mut(&character) else {
            return false;
        };
        *count -= 1;
        if *count == 0 {
            counts.remove(&character);
        }
    }
    counts.is_empty()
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
    writeln!(io::stdout().lock(), "{}", anagram(lines[0], lines[1]))?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
