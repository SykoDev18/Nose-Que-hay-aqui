ejercicio2 <- function(a, b) {
  tryCatch(
    {
      if (b == 0) {
        warning("¡Advertencia! La división es por cero.")
        return(Inf)
      }
      a / b
    },
    warning = function(w) {
      message("Warning: ", w$message)
      return(Inf)
    },
    error = function(e) {
      message("Error: ", e$message)
      return(NA)
    }
  )
}

# Ejemplos:
#ejercicio2(10, 2)   # 5
ejercicio2(10, 0)   # Warning + Inf
#ejercicio2("a", 2)  # Error + NA