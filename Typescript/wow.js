function esperar(ms){
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function ejecutar() {
    console.log("inicio");
    await esperar(2000);
    console.log("Esto se ejecuta despues de dos segundos");
    console.log("fin");
}

ejecutar();