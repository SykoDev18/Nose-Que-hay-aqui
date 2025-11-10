<?php
try {
    $numerador = 10;
    $divisor = 0;
    
    if ($divisor == 0) {
        throw new Exception("Error: No se puede dividir por cero.");
    }
    
    $resultado = $numerador / $divisor;
    echo "El resultado es: " . $resultado;
} catch (Exception $e) {
    echo $e->getMessage();
}
?>