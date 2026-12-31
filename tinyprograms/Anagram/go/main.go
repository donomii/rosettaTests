// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func anagram(left, right string) bool {
	if len(left) != len(right) {
		return false
	}
	counts := make(map[rune]int)
	for _, character := range left {
		counts[character]++
	}
	for _, character := range right {
		if counts[character] == 0 {
			return false
		}
		counts[character]--
		if counts[character] == 0 {
			delete(counts, character)
		}
	}
	return len(counts) == 0
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: anagram INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	lines := strings.Split(string(data), "\n")
	if len(lines) == 3 && lines[2] == "" {
		lines = lines[:2]
	}
	if len(lines) != 2 {
		return fmt.Errorf("input must contain exactly two LF-separated strings")
	}
	_, err = fmt.Println(anagram(lines[0], lines[1]))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
