import argparse
import os
from pathlib import Path
from actions import SmartHomeActions


def parse_args():
    p = argparse.ArgumentParser(description='Demo de reconocimiento facial para hogar inteligente')
    p.add_argument('--mode', choices=['webcam', 'image', 'simulate'], default='simulate')
    p.add_argument('--image_path', type=str, help='Ruta a imagen de prueba')
    p.add_argument('--known_dir', type=str, default='known_faces', help='Directorio con caras conocidas')
    return p.parse_args()


def main():
    args = parse_args()
    known_dir = Path(args.known_dir)
    actions = SmartHomeActions()

    recognizer = None
    if args.mode != 'simulate':
        # import here to avoid heavy dependencies when running simulate
        from face_recog import FaceRecognizer
        recognizer = FaceRecognizer()

    if args.mode == 'simulate':
        print('Modo simulación: mostrando flujo sin reconocimiento real')
        actions.play_music('adult')
        actions.set_lighting('evening')
        actions.set_temperature(22)
        return

    if not known_dir.exists():
        print(f"Directorio {known_dir} no existe. Crea y añade imágenes de ejemplo.")
        return

    recognizer.load_known_faces(str(known_dir))

    if args.mode == 'webcam':
        recognizer.run_webcam_loop(lambda name, is_child: actions.perform_action(name, is_child))
    elif args.mode == 'image':
        if not args.image_path:
            print('Provee --image_path para modo image')
            return
        name, is_child = recognizer.recognize_image(args.image_path)
        actions.perform_action(name, is_child)


if __name__ == '__main__':
    main()
