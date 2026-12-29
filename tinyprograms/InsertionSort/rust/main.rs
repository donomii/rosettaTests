// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn insertion_sort(values: &mut [i64]) {
    for index in 1..values.len() {
        let value = values[index];
        let mut position = index;
        while position > 0 && values[position - 1] > value {
            values[position] = values[position - 1];
            position -= 1;
        }
        values[position] = value;
    }
}

fn solve(text: &str, out: &mut impl Write) -> Result<(), Box<dyn Error>> {
    let mut values = text
        .split_whitespace()
        .map(str::parse::<i64>)
        .collect::<Result<Vec<_>, _>>()?;
    insertion_sort(&mut values);
    for (index, value) in values.iter().enumerate() {
        if index != 0 {
            write!(out, " ")?;
        }
        write!(out, "{}", value)?;
    }
    writeln!(out)?;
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
