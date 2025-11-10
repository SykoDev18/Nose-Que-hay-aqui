ejercicio <- function(x){
    tryCatch({
        sqr(x)
    },
    error = function(e) {}
    )
}