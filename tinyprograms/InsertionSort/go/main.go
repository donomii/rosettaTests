// SPDX-License-Identifier: MIT
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
)

func insertionSort(values []int64) {
	for i := 1; i < len(values); i++ {
		value := values[i]
		position := i
		for position > 0 && values[position-1] > value {
			values[position] = values[position-1]
			position--
		}
		values[position] = value
	}
}

func run() error {
	if len(os.Args) != 2 {
		return fmt.Errorf("usage: insertion-sort INPUT_FILE")
	}
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		return err
	}
	fields := strings.Fields(string(data))
	values := make([]int64, len(fields))
	for i, field := range fields {
		values[i], err = strconv.ParseInt(field, 10, 64)
		if err != nil {
			return fmt.Errorf("invalid signed 64-bit integer %q: %w", field, err)
		}
	}
	insertionSort(values)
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
