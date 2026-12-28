// SPDX-License-Identifier: MIT
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"unicode/utf8"
)

func encode(text string, out io.Writer) error {
	var previous rune
	count := 0
	for _, character := range text {
		if count > 0 && character != previous {
			if _, err := fmt.Fprintf(out, "%d U+%04X\n", count, previous); err != nil {
				return err
			}
			count = 0
		}
		previous = character
		count++
	}
	if count > 0 {
		_, err := fmt.Fprintf(out, "%d U+%04X\n", count, previous)
		return err
	}
	return nil
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: rle INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	out := bufio.NewWriter(os.Stdout)
	if err := encode(string(data), out); err != nil {
		return err
	}
	return out.Flush()
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
