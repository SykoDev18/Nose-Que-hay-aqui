package main

import (
	"fmt"
)

func main() {
	defer func() {
		if r := recover(); r != nil {
			fmt.Println("interrupcion detectada: ", r)
		}
	}()
	x := 10/0
	fmt.Println()
}