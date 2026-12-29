// SPDX-License-Identifier: MIT
package main

import (
	"context"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

func TestInterpreter(t *testing.T) {
	directory := t.TempDir()
	binary := filepath.Join(directory, "brainfuck")
	if output, err := exec.Command("go", "build", "-o", binary, "main.go").CombinedOutput(); err != nil {
		t.Fatalf("build interpreter: %v\n%s", err, output)
	}

	allBytes := make([]byte, 256)
	for i := range allBytes {
		allBytes[i] = byte(i)
	}
	cases := []struct {
		name, program, input, expected string
	}{
		{"zero_loop_followed_by_increment", "[]+.", "", "\x01"},
		{"nested_zero_loop", "[[+]]+.", "", "\x01"},
		{"zero_loop_inside_running_loop", "+[>[-]<-]", "", ""},
		{"nonzero_loop", "+++[-]+.", "", "\x01"},
		{"zero_loop_at_end", "[]", "", ""},
		{"byte_wrapping", "-.+.", "", "\xff\x00"},
		{"high_byte_input_and_eof", ",.,.,.", "\x80\xff", "\x80\xff\x00"},
		{"all_byte_values", strings.Repeat(",.", 256), string(allBytes), string(allBytes)},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			path := filepath.Join(directory, tc.name+".bf")
			if err := os.WriteFile(path, []byte(tc.program), 0600); err != nil {
				t.Fatal(err)
			}
			ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
			defer cancel()
			command := exec.CommandContext(ctx, binary, path)
			command.Stdin = strings.NewReader(tc.input)
			output, err := command.CombinedOutput()
			if err != nil {
				t.Fatalf("run interpreter: %v\n%s", err, output)
			}
			if string(output) != tc.expected {
				t.Fatalf("output = %q, want %q", output, tc.expected)
			}
		})
	}
}
