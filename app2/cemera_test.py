import cv2

def test_camera():
    cam = cv2.VideoCapture(0)

    while True:
        ret, frame = cam.read()

        if not ret:
            print("Camera not working")
            break

        cv2.imshow("FaceTrack AI Camera Test - Press ESC to Exit", frame)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    test_camera()