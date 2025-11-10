package main
import (
	"fmt"
	"log"
	"database/sql"
	"github.com/go-sql-driver/mysql"
)

var db *sql.DB

type cliente struct {
	ID_Cliente int
	Nombre string
	Contacto string
	Direccion string
}

func main() {
	//conexion mysql
	cfg := mysql.NewConfig()
	cfg.User ="root"
	cfg.Passwd = "hola123"
	cfg.Net = "tcp"
	cfg.Addr = "127.0.0.1:3306"
	cfg.DBName = "ferreteriasanmarco"

	//pa los errores
	var err error
	db, err = sql.Open("mysql", cfg.FormatDSN())
	if err != nil {
		log.Fatal(err)
	}

	pingErr := db.Ping()
	if pingErr != nil {
		log.Fatal(pingErr)
	}
	fmt.Println("Conectado a la base de datos MySQL!")

	//cerrar conexion
	defer db.Close()
	fmt.Println("Conexión cerrada.")
}