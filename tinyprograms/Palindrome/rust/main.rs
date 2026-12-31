// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn palindrome(text: &str) -> bool {
    let mut characters = text.chars();
    while let (Some(left), Some(right)) = (characters.next(), characters.next_back()) {
        if left != right {
            return false;
        }
    }
    true
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().collect();
    if args.len() != 2 {
        return Err("usage: main INPUT_FILE".into());
    }
    let text = std::fs::read_to_string(&args[1])?;
    writeln!(io::stdout().lock(), "{}", palindrome(&text))?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{}", error);
        std::process::exit(1);
    }
}
