// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func distance(left, right []rune) int {
	if len(right) > len(left) {
		left, right = right, left
	}
	previous := make([]int, len(right)+1)
	current := make([]int, len(right)+1)
	for j := range previous {
		previous[j] = j
	}
	for i, a := range left {
		current[0] = i + 1
		for j, b := range right {
			cost := 1
			if a == b {
				cost = 0
			}
			current[j+1] = min(previous[j+1]+1, current[j]+1, previous[j]+cost)
		}
		previous, current = current, previous
	}
	return previous[len(right)]
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: edit-distance INPUT_FILE")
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
	_, err = fmt.Println(distance([]rune(lines[0]), []rune(lines[1])))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
