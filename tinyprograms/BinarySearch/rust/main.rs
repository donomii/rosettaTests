// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn first_index(values: &[i64], target: i64) -> Option<usize> {
    let (mut low, mut high) = (0, values.len());
    while low < high {
        let middle = low + (high - low) / 2;
        if values[middle] < target {
            low = middle + 1;
        } else {
            high = middle;
        }
    }
    if values.get(low) == Some(&target) {
        Some(low)
    } else {
        None
    }
}

fn solve(text: &str, out: &mut impl Write) -> Result<(), Box<dyn Error>> {
    let numbers = text
        .split_whitespace()
        .map(str::parse::<i64>)
        .collect::<Result<Vec<_>, _>>()?;
    let (&target, values) = numbers
        .split_first()
        .ok_or("input must contain a target integer")?;
    if values.windows(2).any(|pair| pair[0] > pair[1]) {
        return Err("list must be sorted in ascending order".into());
    }
    match first_index(values, target) {
        Some(index) => writeln!(out, "{}", index)?,
        None => writeln!(out, "-1")?,
    }
    Ok(())
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().collect();
    if args.len() != 2 {
        return Err("usage: main INPUT_FILE".into());
    }
    let text = std::fs::read_to_string(&args[1])?;
    let mut out = io::BufWriter::new(io::stdout().lock());
    solve(&text, &mut out)?;
    out.flush()?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
