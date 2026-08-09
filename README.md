# Cifrado Cesar — Taller 1 SI3006 Ciberseguridad

Punto 4 del taller. Script en Python que cifra y descifra con el metodo Cesar
escogiendo la llave numerica, y que ademas puede romper un texto cifrado por
fuerza bruta usando un diccionario de palabras comunes del español.

## Como se ejecuta

```bash
python3 cesar.py
```

Solo necesita Python 3, no usa librerias externas.

Sale un menu con 4 opciones:

1. Cifrar un texto
2. Descifrar con una clave conocida
3. Descifrar por fuerza bruta (ordenado por probabilidad)
4. Salir

## Como funciona

### Alfabeto de 27 letras

El cifrado trabaja con el alfabeto español completo, con la ñ entre la n y la o:

```python
ALFABETO = "abcdefghijklmnñopqrstuvwxyz"
```

Por eso no se puede usar `ord()` para desplazar. Con 26 letras funcionaba
porque de la `a` a la `z` los codigos van seguidos, pero el codigo de la `ñ`
esta muy lejos del de la `n` y quedaria fuera del rango. Lo que hago es buscar
la posicion dentro del ALFABETO y desplazar sobre el indice:

```python
posicion = ALFABETO.index(caracter)
posicion_nueva = (posicion + clave) % len(ALFABETO)
letra_guardar = ALFABETO[posicion_nueva]
```

Dos cosas que cambian por tener 27 letras: la ñ se cifra como cualquier otra
letra (con clave 1, `n` → `ñ` y `ñ` → `o`), y ahora un texto sin ñ puede
producir ñ al cifrarse. Tambien hay 27 claves posibles en vez de 26.

### Una sola funcion para cifrar y descifrar

Cifrar y descifrar es la misma operacion, lo unico que cambia es para donde se
mueve la letra. Por eso hice una sola funcion con una bandera booleana en vez
de dos funciones repetidas:

```python
def cesar(texto, clave, descifrar):
    if descifrar:
        clave = clave * -1
    ...
```

Con `descifrar = False` desplaza con la clave tal cual y cifra. Con
`descifrar = True` multiplica la clave por -1 y descifra. El modulo de Python
maneja bien los negativos, asi que no toca hacer nada extra para dar la vuelta
al alfabeto.

### Que pasa con las tildes y los otros caracteres

- Las mayusculas se mantienen como mayusculas.
- Las tildes se quitan antes de cifrar (`á` → `a`). La `á` no esta en el
  alfabeto de 27 letras, entonces no habria como recuperarla al descifrar.
  Es una perdida de informacion que asumo.
- Numeros, espacios y signos de puntuacion pasan sin cambios.
- La clave se normaliza con `% 27`, asi que sirven claves como 30, 0 o -3.

### Fuerza bruta con diccionario

Cesar solo tiene 27 claves posibles, entonces las pruebo todas. Para no tener
que leer 27 textos a ojo, cada resultado se puntua contando cuantas de sus
palabras aparecen en el diccionario de 300 palabras comunes que esta en el
mismo archivo (`PALABRAS_COMUNES`).

Los resultados se ordenan de mayor a menor puntaje y la respuesta mas probable
se imprime primero, antes de la lista completa.

Para contar bien, la palabra se corta en cualquier caracter que no sea letra y
no solo en el espacio. Si se cortara solo por espacios, `"de,la"` quedaria como
`"dela"` y no coincidiria con el diccionario.

## Pruebas

### Prueba 1 — Cifrar y descifrar un texto normal

```
Seleccione una opcion: 1
ingrese el texto que desea cifrar: Hola mundo,  esto es una nota de codigo en python
ingrese la clave (numero entero): 3

Texto cifrado:
Krñd oxpgr,  hvwr hv xpd prwd gh frgljr hp sbwkrp
```

Descifrando ese mismo texto con la clave 3:

```
Texto descifrado:
Hola mundo,  esto es una nota de codigo en python
```

Vuelve igual, incluyendo el doble espacio despues de la coma. Se nota que
aparecio una ñ en el texto cifrado aunque el original no tenia: la `l` de
`Hola` esta 3 posiciones antes de la ñ.

### Prueba 2 — Clave fuera del rango 0–26

```
Seleccione una opcion: 1
ingrese el texto que desea cifrar: No se que es el OSINT, entonces demas que le pregunto a mi profesor
ingrese la clave (numero entero): 30

Texto cifrado:
Pr vh txh hv hñ RVLPW, hpwrpfhv ghodv txh ñh suhjxpwr d ol surihvru
```

La clave 30 no se cae, se normaliza a 3 porque 30 % 27 = 3. Aqui se ve otra vez
que salen ñ: `el` quedo como `hñ` y `le` como `ñh`. Las siglas OSINT tambien se
cifran normal porque son letras.

### Prueba 3 — Texto con tildes

```
Seleccione una opcion: 1
ingrese el texto que desea cifrar: En criptografía, el cifrado César, también conocido como cifrado por desplazamiento, código de César o desplazamiento de César
ingrese la clave (numero entero): 7

Texto cifrado:
Lt jyowavnyhmoh, lr jomyhkv Jlzhy, ahsiolt jvtvjokv jvsv jomyhkv wvy klzwrhghsoltav, jvkonv kl Jlzhy v klzwrhghsoltav kl Jlzhy
```

Descifrando con la clave 7:

```
Texto descifrado:
En criptografia, el cifrado Cesar, tambien conocido como cifrado por desplazamiento, codigo de Cesar o desplazamiento de Cesar
```

El texto vuelve bien pero sin tildes, porque la `í` se cifro como `i` y la `é`
como `e`. Es lo esperado.

### Prueba 4 — Alfabeto completo con la Ñ

```
Seleccione una opcion: 1
ingrese el texto que desea cifrar: ABCDEFGHIJKLMNÑOPQRSTUVWXYZ
ingrese la clave (numero entero): 1

Texto cifrado:
BCDEFGHIJKLMNÑOPQRSTUVWXYZA
```

Esta es la prueba mas clara de que el alfabeto es de 27. Todo el alfabeto se
corrio una posicion, la `N` quedo en `Ñ`, la `Ñ` en `O` y la `Z` dio la vuelta
hasta la `A`. Si el alfabeto fuera de 26 la Ñ se habria quedado quieta.

### Prueba 5 — Fuerza bruta sin conocer la clave

Le paso el texto cifrado de la prueba 2 pero sin decirle la clave:

```
Seleccione una opcion: 3
ingrese el texto que desea descifrar: Pr vh txh hv hñ RVLPW, hpwrpfhv ghodv txh ñh suhjxpwr d ol surihvru

>>> Palabra mas probable <<<
Clave 3 | palabras reconocidas: 10
No se que es el OSINT, entonces demas que le pregunto a mi profesor

Todos los resultados (mayor a menor coincidencia):
-------------------------------
Clave  3 | palabras reconocidas: 10 | No se que es el OSINT, entonces demas que le pregunto a mi profesor
Clave  5 | palabras reconocidas:  1 | Ln qc osc cq cj NQGLR, clrnlacq bckyq osc jc ñpceslrn y kg ñpndcqnp
Clave  7 | palabras reconocidas:  1 | Jl oa nqa ao ah LOEJP, ajpljyao zaiwo nqa ha mñacqjpl w ie mñlbaolñ
Clave 15 | palabras reconocidas:  1 | Bd hs fjs sh sz DHWBI, sbidbqsh rsaoh fjs zs egsujbid o aw egdtshdg
Clave 18 | palabras reconocidas:  1 | Ya ep cgp pe pw AETYF, pyfayñpe opxme cgp wp bdprgyfa m xt bdaqpead
Clave 24 | palabras reconocidas:  1 | Su yk wak ky kq UYÑSZ, kszusiky jkrgy wak qk vxkmaszu g rñ vxulkyux
Clave 26 | palabras reconocidas:  1 | Qs wi uyi iw io SWMQX, iqxsqgiw hipew uyi oi tvikyqxs e pm tvsjiwsv
Clave  0 | palabras reconocidas:  0 | Pr vh txh hv hñ RVLPW, hpwrpfhv ghodv txh ñh suhjxpwr d ol surihvru
...
-------------------------------
```

Encontro la clave sin ayuda. Saco 10 palabras reconocidas contra 1 de las que
le siguen, asi que la diferencia es clara y no toca leer las otras 26 opciones.
Ademas devuelve clave 3 y no 30, porque son la misma clave.

## Conclusion

Cesar no sirve como proteccion real. Solo hay 27 claves, el programa las prueba
todas en milisegundos y con un diccionario basico acierta cual es la correcta
sin que uno tenga que revisar nada. Sirve unicamente como ejemplo de cifrado
por sustitucion.
