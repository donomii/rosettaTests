// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"unicode/utf8"
)

func balanced(text string) bool {
	var expected []rune
	for _, character := range text {
		switch character {
		case '(':
			expected = append(expected, ')')
		case '[':
			expected = append(expected, ']')
		case '{':
			expected = append(expected, '}')
		case ')', ']', '}':
			if len(expected) == 0 || expected[len(expected)-1] != character {
				return false
			}
			expected = expected[:len(expected)-1]
		}
	}
	return len(expected) == 0
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: balanced-brackets INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	_, err = fmt.Println(balanced(string(data)))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
