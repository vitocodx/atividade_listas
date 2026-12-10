def calcula_area_circulo(r):
    return r * r * 3.14
def calcula_area_triangulo (B, H):
    return  B * H / 2

def calcula_area_retangulo (b, h):
    return b * h 


print("Cauculo de areas de figuras geometricas")
print("1.circulo")
print("2.triangulo")
print("3.retangulo")
area  = int(input("qual figura deseja caucular a area?"))

if area == 1:
    r = int(input("diga o valor do raio"))
    print(calcula_area_circulo(r))

elif area == 2:
    B = int(input("digite o valor da base"))
    H = int(input("digite a altura"))
    print(calcula_area_triangulo(B, H))

elif area == 3:
    b = int(input("digite a base"))
    h =  int(input("digite a altura "))
    print(calcula_area_retangulo(b,h))

else:
    print("entrada invalida")






