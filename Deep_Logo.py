def leer_matriz(nombre_archivo):
    matriz = []
    with open(nombre_archivo, "r") as f:
        for linea in f:
            
            fila = [int(x) for x in linea.strip().split()]
            matriz.append(fila)
    return matriz


pre_arr1 = leer_matriz("pre_arr1.txt")
pre_arr2 = leer_matriz("pre_arr2.txt")
pre_arr3 = leer_matriz("pre_arr3.txt")
pre_arr4 = leer_matriz("pre_arr4.txt")
pre_arr5 = leer_matriz("pre_arr5.txt")

pre_arrays = [pre_arr1, pre_arr2, pre_arr3 , pre_arr4, pre_arr5]
post_arrays = []

for arr in pre_arrays:
    post_arrays.append([(-1 if num == 0 else 1) for sub in arr for num in sub])

matriz_r = [[0 for _ in range(64)] for _ in range(64)]


for post_arr in post_arrays:
    matriz_temp = [[0 for _ in range(len(post_arr))] for _ in range(len(post_arr))]
    for x in range(len(post_arr)):
        for y in range(len(post_arr)):
            matriz_temp[x][y] = post_arr[x] * post_arr[y]
    
    for x in range(len(matriz_r)):
        for y in range(len(matriz_r)):
            if x != y:
                matriz_r[x][y] += matriz_temp[x][y]


arr_nuevo = [
  -1,-1, 1, 1, 1, 1,-1, 1,
  -1, 1, 1, 1, 1, 1,-1,-1,
  -1,-1,-1,-1,-1,-1,-1,-1,
   1,-1,-1,-1,-1,-1,-1, 1,
  1,-1, 1, 1, 1,-1,-1,-1,
  1, 1, 1, 1, 1, 1,-1,-1,
  1,-1, 1, 1, 1, 1,-1,-1,
  1,-1, 1, 1,-1, 1, 1,-1
]

def actualizar(vector, matriz):
    res = []
    for x in range(len(vector)):
        suma = 0
        for y in range(len(matriz[0])):
            suma += matriz[x][y] * vector[y]
        res.append(1 if suma >= 0 else -1)
    return res

def to_mat(arr_ej):
 for i in range(0, len(arr_ej), 8):
    fila = ["" if x == -1 else x for x in arr_ej[i:i+8]]
    print(fila)

max_iter = 100
for i in range(max_iter):
    print("Iteracion: ", i)
    arr_aux = arr_nuevo.copy()
    arr_nuevo = actualizar(arr_nuevo, matriz_r)
    to_mat(arr_nuevo)
    if arr_nuevo == arr_aux:
        print("El vector ha convergido.")
        break
else:
    print("No convergió en 100 iteraciones")

print("\nMatriz final (8x8):")
to_mat(arr_nuevo)

