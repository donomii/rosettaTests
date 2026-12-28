// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
)

func binarySearch(values []int64, target int64) int {
	low, high := 0, len(values)
	for low < high {
		middle := low + (high-low)/2
		if values[middle] < target {
			low = middle + 1
		} else {
			high = middle
		}
	}
	if low < len(values) && values[low] == target {
		return low
	}
	return -1
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: binary-search INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	fields := strings.Fields(string(data))
	if len(fields) == 0 {
		return fmt.Errorf("input must contain a target integer")
	}
	numbers := make([]int64, len(fields))
	for i, field := range fields {
		numbers[i], err = strconv.ParseInt(field, 10, 64)
		if err != nil {
			return fmt.Errorf("invalid signed 64-bit integer %q: %w", field, err)
		}
	}
	target, values := numbers[0], numbers[1:]
	for i := 1; i < len(values); i++ {
		if values[i] < values[i-1] {
			return fmt.Errorf("list must be sorted in ascending order")
		}
	}
	_, err = fmt.Println(binarySearch(values, target))
	return err
}

func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
