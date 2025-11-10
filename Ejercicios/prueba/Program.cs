using System;

class ManejoExcepciones
{
    static double DividirNumeros(double divisor, double dividendo)
    {
        if (dividendo == 0)
        {
            throw new DivideByZeroException("El dividendo no puede ser cero.");
        }

        return divisor / dividendo;
    }

    static void EjecutarDivision()
    {
        try
        {
            Console.WriteLine("Introduce el divisor:");
            double divisor = Convert.ToDouble(Console.ReadLine());

            Console.WriteLine("Introduce el dividendo:");
            double dividendo = Convert.ToDouble(Console.ReadLine());

            double resultado = DividirNumeros(divisor, dividendo);
            Console.WriteLine($"El resultado es: {resultado}");
        }
        catch (FormatException ex) // Excepción por entrada no válida
        {
            Console.WriteLine("Error: Introduce solo números válidos.");
        }
        catch (DivideByZeroException ex) // Excepción personalizada
        {
            Console.WriteLine($"Error: {ex.Message}");
        }
        catch (Exception ex) // Excepción genérica
        {
            Console.WriteLine($"Ocurrió un error inesperado: {ex.Message}");
        }
        finally
        {
            Console.WriteLine("La operación ha finalizado.");
        }
    }

    static void Main(string[] args)
    {
        try
        {
            EjecutarDivision();
        }
        catch (Exception ex)
        {
            Console.WriteLine($"Error en el proceso: {ex.Message}");
        }

        Console.WriteLine("Programa terminado.");
    }
}