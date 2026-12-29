// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
	"unicode/utf8"
)

func longestIncreasingSubsequence(values []int64) int {
	lengths := make([]int, len(values))
	best := 0
	for i, value := range values {
		lengths[i] = 1
		for j := 0; j < i; j++ {
			if values[j] < value && lengths[j]+1 > lengths[i] {
				lengths[i] = lengths[j] + 1
			}
		}
		if lengths[i] > best {
			best = lengths[i]
		}
	}
	return best
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: longest-increasing-subsequence INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	if !utf8.Valid(data) {
		return fmt.Errorf("input must be valid UTF-8")
	}
	fields := strings.Fields(string(data))
	values := make([]int64, len(fields))
	for i, field := range fields {
		values[i], err = strconv.ParseInt(field, 10, 64)
		if err != nil {
			return fmt.Errorf("invalid signed 64-bit integer %q: %w", field, err)
		}
	}
	_, err = fmt.Println(longestIncreasingSubsequence(values))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
