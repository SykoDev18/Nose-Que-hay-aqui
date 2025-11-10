package main
import(
	"fmt"
	"os"
	"os/signal"
	"syscall"
)

func main(){
	sigChan := make(chan os.Signal, 1)
	signal.Notify(sigChan, syscall.SIGINT, syscall.SIGTERM)

	fmt.Println("Presiona Ctrl + c para generar ua interrupcion de software")
	sig := <-sigChan
	fmt.Println("\nInterrucion recibida", sig)
}