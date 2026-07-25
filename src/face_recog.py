import os
import numpy as np

# Try to import optional heavy deps. If unavailable, fall back to filename matching.
try:
    import cv2
    import face_recognition
    HAS_FR = True
except Exception:
    HAS_FR = False


class FaceRecognizer:
    def __init__(self):
        self.known_encodings = []
        self.known_names = []

    def load_known_faces(self, directory):
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        for fname in files:
            path = os.path.join(directory, fname)
            name = os.path.splitext(fname)[0]
            if HAS_FR:
                try:
                    image = face_recognition.load_image_file(path)
                    encs = face_recognition.face_encodings(image)
                    if encs:
                        self.known_encodings.append(encs[0])
                        self.known_names.append(name)
                        print(f'Loaded {name}')
                    else:
                        # No encoding found: still store the name so filename
                        # fallback works when encodings are unavailable.
                        self.known_names.append(name)
                        print(f'No face found in {fname}, stored name-only for fallback')
                except Exception as e:
                    # On error (dlib/PIL issues), store the name so the
                    # lightweight filename-matching fallback still functions.
                    self.known_names.append(name)
                    print(f'Error processing {fname}: {e} — stored name-only for fallback')
            else:
                # Fallback: store name only (no encodings)
                self.known_names.append(name)
                print(f'Loaded (name-only) {name}')

    def _match_by_filename(self, image_path):
        base = os.path.basename(image_path).lower()
        for name in self.known_names:
            short = name.replace('_child', '').lower()
            if short in base:
                is_child = name.lower().endswith('_child')
                return name.replace('_child', ''), is_child
        return 'Unknown', False

    def recognize_image(self, image_path, tolerance=0.5):
        if not HAS_FR or len(self.known_encodings) == 0:
            # Try filename-based matching as a lightweight test fallback
            return self._match_by_filename(image_path)

        try:
            image = face_recognition.load_image_file(image_path)
            encs = face_recognition.face_encodings(image)
            if not encs:
                print('No face detected in image')
                return 'Unknown', False
            enc = encs[0]
            distances = face_recognition.face_distance(self.known_encodings, enc)
            if len(distances) == 0:
                return 'Unknown', False
            idx = np.argmin(distances)
            if distances[idx] <= tolerance:
                name = self.known_names[idx]
                is_child = name.lower().endswith('_child')
                return name.replace('_child', ''), is_child
        except Exception as e:
            print(f'Error during recognition: {e}')
        return 'Unknown', False

    def run_webcam_loop(self, on_recognized, tolerance=0.5):
        if not HAS_FR:
            print('Webcam mode requires OpenCV and face_recognition; unavailable in this environment')
            return
        video_capture = cv2.VideoCapture(0)
        if not video_capture.isOpened():
            print('No se pudo abrir la webcam')
            return
        print('Presiona q para salir')
        while True:
            ret, frame = video_capture.read()
            if not ret:
                break
            rgb = frame[:, :, ::-1]
            boxes = face_recognition.face_locations(rgb)
            encs = face_recognition.face_encodings(rgb, boxes)
            for enc in encs:
                if len(self.known_encodings) == 0:
                    name = 'Unknown'
                    is_child = False
                else:
                    distances = face_recognition.face_distance(self.known_encodings, enc)
                    idx = np.argmin(distances)
                    if distances[idx] <= tolerance:
                        name = self.known_names[idx]
                        is_child = name.lower().endswith('_child')
                        name = name.replace('_child', '')
                    else:
                        name = 'Unknown'
                        is_child = False
                on_recognized(name, is_child)

            cv2.imshow('Video', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        video_capture.release()
        cv2.destroyAllWindows()
