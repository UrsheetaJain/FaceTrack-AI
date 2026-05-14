import cv2
import numpy as np
import os

DATASET_PATH = "media/dataset"
MODEL_PATH = "media/trainer.yml"

def train_model():
    faces = []
    labels = []

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    for student_id in os.listdir(DATASET_PATH):
        student_path = os.path.join(DATASET_PATH, student_id)

        if not os.path.isdir(student_path):
            continue

        for img in os.listdir(student_path):
            path = os.path.join(student_path, img)

            gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if gray is None:
                continue

            detected = detector.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in detected:
                faces.append(gray[y:y+h, x:x+w])
                labels.append(int(student_id))

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))
    recognizer.save(MODEL_PATH)

    print("Training complete")

if __name__ == "__main__":
    train_model()