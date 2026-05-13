from fractions import Fraction
import math

print("METODO DE SIMPSON")


funcion = input("Ingresa la funcion en x: ")
a = Fraction(input("Limite inferior(a): "))
b = Fraction(input("Limite superior(b): "))
n = int(input("Ingrese el valor de n: "))

h = (b - a) / n

def f(x):
    return eval(funcion, {"x": float(x), "math": math})

print("\n i\t x\t\t f(x)")

x_vals = []
fx_vals = []

for i in range(n + 1):

    x = a + i * h
    fx = f(x)

    fx_frac = Fraction(fx).limit_denominator()

    x_vals.append(x)
    fx_vals.append(fx_frac)

    print(
        i,
        "\t", f"{x} = {float(x):.4f}",
        "\t", f"{fx_frac} = {float(fx_frac):.4f}"
    )



resultado = 0


if n % 2 == 0:

    suma = fx_vals[0] + fx_vals[n]

    for i in range(1, n):

        if i % 2 == 0:
            suma += 2 * fx_vals[i]
        else:
            suma += 4 * fx_vals[i]

    resultado = (h / 3) * suma

    print("\nSe utilizo Simpson 1/3")


else:

    
    suma1 = fx_vals[0] + fx_vals[n - 3]

    for i in range(1, n - 3):

        if i % 2 == 0:
            suma1 += 2 * fx_vals[i]
        else:
            suma1 += 4 * fx_vals[i]

    resultado1 = (h / 3) * suma1

 
    resultado2 = (3 * h / 8) * (
        fx_vals[n - 3]
        + 3 * fx_vals[n - 2]
        + 3 * fx_vals[n - 1]
        + fx_vals[n]
    )

    resultado = resultado1 + resultado2



print("\nh =", h, "=", format(float(h), ".4f"))
print("Resultado =", resultado, "=", format(float(resultado), ".6f"))

# Error
try:
    real = Fraction(input("\nIngresa el valor real de la integral: "))
    error = abs(float(real) - float(resultado))

    print("Error absoluto =", format(error, ".6f"))

except:
    print("No se pudo calcular el error")