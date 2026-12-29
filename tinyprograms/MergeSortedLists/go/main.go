// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
	"unicode/utf8"
)

func parseList(line string) ([]int64, error) {
	fields := strings.Fields(line)
	values := make([]int64, len(fields))
	for i, field := range fields {
		value, err := strconv.ParseInt(field, 10, 64)
		if err != nil {
			return nil, fmt.Errorf("invalid signed 64-bit integer %q: %w", field, err)
		}
		if i > 0 && value < values[i-1] {
			return nil, fmt.Errorf("each list must be sorted in ascending order")
		}
		values[i] = value
	}
	return values, nil
}

func merge(left, right []int64) []int64 {
	result := make([]int64, 0, len(left)+len(right))
	i, j := 0, 0
	for i < len(left) && j < len(right) {
		if left[i] <= right[j] {
			result = append(result, left[i])
			i++
		} else {
			result = append(result, right[j])
			j++
		}
	}
	result = append(result, left[i:]...)
	return append(result, right[j:]...)
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: merge-sorted-lists INPUT_FILE")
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
		return fmt.Errorf("input must contain exactly two LF-separated lists")
	}
	left, err := parseList(lines[0])
	if err != nil {
		return err
	}
	right, err := parseList(lines[1])
	if err != nil {
		return err
	}
	values := merge(left, right)
	fields := make([]string, len(values))
	for i, value := range values {
		fields[i] = strconv.FormatInt(value, 10)
	}
	_, err = fmt.Println(strings.Join(fields, " "))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
