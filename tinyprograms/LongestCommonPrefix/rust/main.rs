// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn common_prefix(text: &str) -> &str {
    let mut lines = text.strip_suffix('\n').unwrap_or(text).split('\n');
    let mut prefix = lines.next().unwrap_or("");
    for line in lines {
        let mut bytes = 0;
        for (left, right) in prefix.chars().zip(line.chars()) {
            if left != right {
                break;
            }
            bytes += left.len_utf8();
        }
        prefix = &prefix[..bytes];
        if prefix.is_empty() {
            break;
        }
    }
    prefix
}

fn solve(text: &str, out: &mut impl Write) -> Result<(), Box<dyn Error>> {
    writeln!(out, "{}", common_prefix(text))?;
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
