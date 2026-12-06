#!/usr/bin/env python3
"""
hash.py - Calcula el hash MD5, SHA-1 o SHA-256 de un texto o de un archivo.

Ejemplos de uso:
    python hash.py -a sha256 -t "Hola mundo"
    python hash.py -a md5 -f secreto.txt
    python hash.py -a sha1            (pide el texto por pantalla)
"""

import argparse
import hashlib  
import sys

ALGORITMOS = ("md5", "sha1", "sha256")


# ---------------------------------------------------------------------------
# Funciones a implementar
# ---------------------------------------------------------------------------

def hash_texto(texto: str, algoritmo: str) -> str:
    h = hashlib.new(algoritmo) # Se crea el objeto de hash
    h.update(texto.encode()) # Se toma el texto como bytes y se le proporcionan los datos al objeto hash
    return h.hexdigest()


def hash_archivo(ruta: str, algoritmo: str) -> str:
    h = hashlib.new(algoritmo)
    # Usamos un bucle de lectura para no saturar la memoria al leer archivos grandes
    with open(ruta, "rb") as f:
        while True:
            trozo = f.read(4096)    # lee hasta 4096 bytes
            if not trozo:           # b"" → se acabó el archivo
                break
            h.update(trozo)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Entrada / salida
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="hash.py",
        description="Calcula el hash MD5, SHA-1 o SHA-256 de un texto o de un archivo.",
        epilog=(
            "Ejemplos:\n"
            '  python hash.py -a sha256 -t "Hola mundo"\n'
            "  python hash.py -a md5 -f secreto.txt\n"
            "  python hash.py -a sha1   (pide el texto por pantalla)"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-a", "--algoritmo",
        choices=ALGORITMOS,
        required=True,
        help="algoritmo de hash a utilizar: md5 | sha1 | sha256",
    )
    origen = parser.add_mutually_exclusive_group()
    origen.add_argument(
        "-t", "--texto",
        metavar="TEXTO",
        help='texto del que calcular el hash (entre comillas si tiene espacios)',
    )
    origen.add_argument(
        "-f", "--archivo",
        metavar="RUTA",
        help="ruta del archivo del que calcular el hash",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        if args.archivo:
            resultado = hash_archivo(args.archivo, args.algoritmo)
            origen = args.archivo
        else:
            texto = args.texto if args.texto is not None else input("Introduce el texto: ")
            resultado = hash_texto(texto, args.algoritmo)
            origen = f'"{texto}"'
    except FileNotFoundError:
        print(f"Error: no se encuentra el archivo '{args.archivo}'", file=sys.stderr)
        return 1
    except NotImplementedError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    print(f"{args.algoritmo.upper()} ({origen}) = {resultado}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
