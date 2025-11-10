package main
import "fmt"

func main(){
	defer fmt.Println("Algo se esta quemando")

	fmt.Println("Hola mundo")
}