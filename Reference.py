import cv2
import json
from Object_Defection import getfeatures, getcontours

REFERENCE_FILE = "reference.json"

def main():
    cap = cv2.VideoCapture()
    while True:
        ok, frame = cap.read()
        if not ok:
            print("Failed to read from webcam.")
            break
 
        contour = getcontours(frame)
 
        if contour is not None:
            features = getfeatures(contour)
            cv2.drawContours(frame, [contour], -1, (0, 255, 0), 2)
            cv2.putText(
                frame, "Gear detected - press SPACE to save",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2
            )
        else:
            features = None
            cv2.putText(
                frame, "No gear detected",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2
            )
 
        cv2.imshow("Capture Reference Gear", frame)
        key = cv2.waitKey(1) & 0xFF
 
        if key == ord('q'):
            print("Quit without saving.")
            break
 
        if key == ord(' ') and features is not None:
            with open(REFERENCE_FILE, "w") as f:
                json.dump(features, f, indent=2)
            print(f"Saved reference measurements to {REFERENCE_FILE}:")
            print(features)
            break
 
    cap.release()
    cv2.destroyAllWindows()
 
 
if __name__ == "__main__":
    main()