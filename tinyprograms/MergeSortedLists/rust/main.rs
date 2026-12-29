// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn parse_list(line: &str) -> Result<Vec<i64>, Box<dyn Error>> {
    let values = line
        .split_whitespace()
        .map(str::parse::<i64>)
        .collect::<Result<Vec<_>, _>>()?;
    if values.windows(2).any(|pair| pair[0] > pair[1]) {
        return Err("each list must be sorted in ascending order".into());
    }
    Ok(values)
}

fn merge(left: &[i64], right: &[i64]) -> Vec<i64> {
    let mut result = Vec::with_capacity(left.len() + right.len());
    let (mut i, mut j) = (0, 0);
    while i < left.len() && j < right.len() {
        if left[i] <= right[j] {
            result.push(left[i]);
            i += 1;
        } else {
            result.push(right[j]);
            j += 1;
        }
    }
    result.extend_from_slice(&left[i..]);
    result.extend_from_slice(&right[j..]);
    result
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
        return Err("input must contain exactly two LF-separated lists".into());
    }
    let values = merge(&parse_list(lines[0])?, &parse_list(lines[1])?);
    let mut out = io::BufWriter::new(io::stdout().lock());
    for (index, value) in values.iter().enumerate() {
        if index != 0 {
            write!(out, " ")?;
        }
        write!(out, "{}", value)?;
    }
    writeln!(out)?;
    out.flush()?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
