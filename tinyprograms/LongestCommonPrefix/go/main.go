// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func commonPrefix(lines []string) string {
	if len(lines) == 0 {
		return ""
	}
	prefix := []rune(lines[0])
	for _, line := range lines[1:] {
		matched := 0
		for _, character := range line {
			if matched == len(prefix) || prefix[matched] != character {
				break
			}
			matched++
		}
		prefix = prefix[:matched]
		if len(prefix) == 0 {
			break
		}
	}
	return string(prefix)
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: longest-common-prefix INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	var lines []string
	if len(data) != 0 {
		lines = strings.Split(strings.TrimSuffix(string(data), "\n"), "\n")
	}
	_, err = fmt.Println(commonPrefix(lines))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
