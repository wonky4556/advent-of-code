package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

var (
	input []string
)

func main() {
	loadFile()
	fmt.Println("-----PART 1-----")
	partOne()
	fmt.Println("-----PART 2-----")
	partTwo()
}

func partOne() {
	var solution int64
	for _, line := range input {
		for _, set := range strings.Split(line, ",") {
			interval := strings.Split(set, "-")
			startInt, _ := strconv.ParseInt(interval[0], 10, 64)
			endInt, _ := strconv.ParseInt(interval[1], 10, 64)

			for i := startInt; i <= endInt; i++ {
				si := fmt.Sprintf("%d", i)
				if len(si)%2 != 0 {
					continue
				}

				p1 := si[:len(si)/2]
				p2 := si[len(si)/2:]

				if p1 == p2 {
					solution += i
				}

			}
		}
	}
	fmt.Println(solution)
}

func partTwo() {
	var solution int64
	for _, line := range input {
		for _, set := range strings.Split(line, ",") {
			interval := strings.Split(set, "-")
			startInt, _ := strconv.ParseInt(interval[0], 10, 64)
			endInt, _ := strconv.ParseInt(interval[1], 10, 64)

			for i := startInt; i <= endInt; i++ {
				si := fmt.Sprintf("%d", i)
				if isRepeated(si) {
					solution += i
				}
			}
		}
	}

	fmt.Println(solution)
}

func isRepeated(str string) bool {
	L := len(str)
	for i := 1; i <= L/2; i++ {
		if L%i != 0 {
			continue
		}

		pattern := str[:i]
		repeats := L / i

		valid := true
		for j := 1; j < repeats; j++ {
			if str[j*i:(j+1)*i] != pattern {
				valid = false
				break
			}
		}

		if valid {
			return true
		}
	}

	return false
}

func loadFile() {
	file, err := os.Open("_input.txt")
	if err != nil {
		panic(err)
	}
	defer file.Close()

	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		input = append(input, scanner.Text())
	}
	if err := scanner.Err(); err != nil {
		panic(err)
	}
}
