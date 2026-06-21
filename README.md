<div align="center">

# Cifrado Cesar

### Script en Python para cifrar y descifrar texto usando desplazamiento Cesar con soporte para caracteres en espanol.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Caesar%20Cipher-purple)
![Mode](https://img.shields.io/badge/Mode-Encrypt%20%7C%20Decrypt-green)
![Topic](https://img.shields.io/badge/Topic-Cryptography-yellow)
![Use](https://img.shields.io/badge/Use-Academic%20Practice-orange)

</div>

---

## Descripcion

Este repositorio contiene una implementacion del cifrado Cesar en Python. El programa permite desplazar letras dentro de un alfabeto definido para cifrar o descifrar mensajes, manteniendo los caracteres que no pertenecen al alfabeto original.

El script principal es:

```text
Cesar-Encrypt-Desencrypt.py
```

## Caracteristicas

- Cifra texto usando una clave numerica.
- Descifra texto aplicando el desplazamiento inverso.
- Mantiene espacios, numeros y simbolos sin modificarlos.
- Incluye letras mayusculas y minusculas.
- Incluye caracteres usados en espanol como `Ñ`, vocales acentuadas y `Ü`.

## How-To: ejecutar el programa

1. Clona el repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el script con Python 3.

```bash
git clone https://github.com/iClexi/Cifrado-Cesar.git
cd Cifrado-Cesar
python Cesar-Encrypt-Desencrypt.py
```

## Requisitos

- Python 3 instalado.
- Terminal o consola.
- No requiere librerias externas.

## Concepto usado

El cifrado Cesar sustituye cada letra por otra que se encuentra una cantidad fija de posiciones mas adelante dentro del alfabeto.

Ejemplo conceptual:

```text
Texto: HOLA
Clave: 3
Resultado: KROD
```

## Estructura

```text
Cifrado-Cesar/
├── Cesar-Encrypt-Desencrypt.py
└── README.md
```

## Uso academico

Este proyecto sirve para practicar fundamentos de criptografia clasica, manipulacion de cadenas, funciones, ciclos y logica modular en Python.
