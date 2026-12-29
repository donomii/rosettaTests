// SPDX-License-Identifier: MIT
use std::error::Error;
use std::io::{self, Write};

fn palindrome(text: &str) -> bool {
    let characters: Vec<_> = text.chars().collect();
    for left in 0..characters.len() / 2 {
        let right = characters.len() - 1 - left;
        if characters[left] != characters[right] {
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
