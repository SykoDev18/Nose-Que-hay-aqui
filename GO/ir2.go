package main
import (
	"fmt"
	"os"
	"syscall"
)

func main() {
	fmt.Println("Enviado interrucion")
	syscall.Kill(os.Getpid(), syscall.SIGTERM)
}