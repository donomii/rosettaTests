// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"unicode/utf8"
)

func palindrome(text string) bool {
	for left, right := 0, len(text); left < right; {
		first, firstSize := utf8.DecodeRuneInString(text[left:right])
		last, lastSize := utf8.DecodeLastRuneInString(text[left:right])
		if first != last {
			return false
		}
		left += firstSize
		right -= lastSize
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
