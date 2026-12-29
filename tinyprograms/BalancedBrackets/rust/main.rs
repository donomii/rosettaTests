// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn balanced(text: &str) -> bool {
    let mut expected = Vec::new();
    for character in text.chars() {
        match character {
            '(' => expected.push(')'),
            '[' => expected.push(']'),
            '{' => expected.push('}'),
            ')' | ']' | '}' => {
                if expected.pop() != Some(character) {
                    return false;
                }
            }
            _ => {}
        }
    }
    expected.is_empty()
}

fn solve(text: &str, out: &mut impl Write) -> Result<(), Box<dyn Error>> {
    writeln!(out, "{}", balanced(text))?;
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
