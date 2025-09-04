import numpy as np

#Funcion de rotacion para el eje X
def rot_x(x, y, z, theta):
    '''
    Descripcion:
    Funcion que permite calcular la rotacion en el eje X
    
    Parameters:
        x (float): valor del eje x
        y (float): valor del eje y
        z (float): valor del eje z
        theta (float) : valor del angulo theta deseado a rotar   
    Returns:
        array: Retornara el np.array con los valores ya rotados
    '''
    #Se convierten los grados a radianes para trabajar con eso
    grados = np.radians(theta)
    #Se crea el array con los parametros recibidos por la funcion
    array = np.array ([x,y,z], dtype=float)
    
    
    #Se crea la Matriz de rotacion para el eje X    
    matriz_rot_x = np.array (
        [[1,0,0], 
        [0, np.cos(grados), -np.sin(grados)], 
        [0, np.sin(grados), np.cos(grados)]
    ])
    
    #Realizar Multiplicacion
    multiplicacion = np.matmul(matriz_rot_x, array) 
    #Redondear a 2 Digitos
    resultado = np.round(multiplicacion,2)
    #Imprimir Resultado
    print(f"Resultado de Rotacion:  {resultado}") 
    pass


#Funcion de rotacion para el eje Y
def rot_y(x, y, z, theta):
    '''
    Descripcion:
    Funcion que permite calcular la rotacion en el eje Y

    Parameters:
        x (float): valor del eje x
        y (float): valor del eje y
        z (float): valor del eje z
        theta (float) : valor del angulo theta deseado a rotar

    Returns:
        array: Retornara el np.array con los valores ya rotados
    '''
    #Se convierten los grados a radianes para trabajar con eso
    grados = np.radians(theta)
    #Se crea el array con los parametros recibidos por la funcion
    array = np.array ([x,y,z], dtype=float)
    
    
    
    #Se crea la Matriz de rotacion para el eje Y    
    matriz_rot_y = np.array ([
        [np.cos(grados), 0, np.sin(grados)], 
        [0,1,0], 
        [-np.sin(grados), 0, np.cos(grados)]
    ])
    
    #Realizar Multiplicacion
    multiplicacion = np.matmul(matriz_rot_y,array) 
    #Redondear a 2 Digitos
    resultado = np.round(multiplicacion,2)
    #Imprimir Resultado
    print(f"Resultado de Rotacion:  {resultado}") 
    pass


#Funcion de rotacion para el eje Z
def rot_z(x, y, z, theta):
    '''
    Descripcion:
    Funcion que permite calcular la rotacion en el eje Z

    Parameters:
        x (float): valor del eje x
        y (float): valor del eje y
        z (float): valor del eje z
        theta (float) : valor del angulo theta deseado a rotar

    Returns:
        array: Retornara el np.array con los valores ya rotados
    '''
    #Se convierten los grados a radianes para trabajar con eso
    grados = np.radians(theta)
    #Se crea el array con los parametros recibidos por la funcion
    array = np.array ([x,y,z], dtype=float)
    
    
    
    #Se crea la Matriz de rotacion para el eje Z
    matriz_rot_z = np.array([[
        np.cos(grados), -np.sin(grados), 0], 
        [np.sin(grados), np.cos(grados), 0], 
        [0,0,1]
    ])
    #Realizar Multiplicacion
    multiplicacion = np.matmul(matriz_rot_z, array) 
    #Redondear a 2 Digitos
    resultado = np.round(multiplicacion,2)
    #Imprimir Resultado
    print(f"Resultado de Rotacion:  {resultado}") 
    pass


def rotar(x, y, z, theta, axis):
    match axis:     #Utilamos match ya que deseamos validar que se eliga un eje valido para rotar y en python no existe la instruccion Switch
        case 'X':
            rot_x(x,y,z,theta)
        case 'Y':
            rot_y(x,y,z,theta)
        case 'Z':
            rot_z(x,y,z,theta)
        case _:
            print("Opcion no Valida.")
    pass

#Se prueba el funcionamiento ingresando(Valor del Eje X, Valor del Eje Y, Valor del Eje Z, Angulo deseado a rotar, Eje deseado a rotar)
rotar(20,35.7,40,90,"Y")