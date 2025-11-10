package main
import "fmt"

func main(){
	defer func(){
		r:=recover()
		fmt.Println("Recuperado de:", r)
		fmt.Println("Juan esta vivo")
	}()
	panic("juan se petateo")
}