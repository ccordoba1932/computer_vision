#!/usr/bin/env python3
import os
import argparse
import urllib.request
from pathlib import Path

KNOWN_DIR = Path('../known_faces').resolve()
EXAMPLES_DIR = Path('.').resolve()

KNOWN_DIR.mkdir(parents=True, exist_ok=True)
EXAMPLES_DIR.mkdir(parents=True, exist_ok=True)


def download(url, dest):
    try:
        print(f'Descargando {url} -> {dest}')
        urllib.request.urlretrieve(url, dest)
        print('Hecho')
    except Exception as e:
        print(f'Error descargando {url}: {e}')


def main():
    p = argparse.ArgumentParser(description='Descargar imágenes de ejemplo para el demo')
    p.add_argument('--adult_url', help='URL de la imagen del adulto', required=False)
    p.add_argument('--child_url', help='URL de la imagen del niño', required=False)
    args = p.parse_args()

    print('Este script guardará 2 imágenes en known_faces/ y una copia en examples/')
    if not args.adult_url:
        args.adult_url = input('Introduce URL para la imagen del adulto (ej: https://...): ').strip()
    if not args.child_url:
        args.child_url = input('Introduce URL para la imagen del niño (ej: https://...): ').strip()

    adult_path = KNOWN_DIR / 'Alice.jpg'
    child_path = KNOWN_DIR / 'Tom_child.jpg'
    example_copy = EXAMPLES_DIR / 'test_Alice.jpg'

    if args.adult_url:
        download(args.adult_url, adult_path)
        # copy to examples
        try:
            urllib.request.urlretrieve(args.adult_url, example_copy)
        except Exception:
            pass
    if args.child_url:
        download(args.child_url, child_path)

    print('\nListo. Ahora puedes ejecutar:')
    print('python src/main.py --mode image --image_path examples/test_Alice.jpg')


if __name__ == '__main__':
    main()
