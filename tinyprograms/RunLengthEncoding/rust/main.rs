// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn solve(text: &str, out: &mut impl Write) -> Result<(), Box<dyn Error>> {
    let mut previous = None;
    let mut count = 0usize;
    for character in text.chars() {
        if let Some(last) = previous {
            if last != character {
                writeln!(out, "{} U+{:04X}", count, last as u32)?;
                count = 0;
            }
        }
        previous = Some(character);
        count += 1;
    }
    if let Some(last) = previous {
        writeln!(out, "{} U+{:04X}", count, last as u32)?;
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
