// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"unicode/utf8"
)

func palindrome(text string) bool {
	characters := []rune(text)
	for left, right := 0, len(characters)-1; left < right; left, right = left+1, right-1 {
		if characters[left] != characters[right] {
			return false
		}
	}
	return true
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: palindrome INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	_, err = fmt.Println(palindrome(string(data)))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
