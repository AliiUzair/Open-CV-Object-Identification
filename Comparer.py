
import json
import cv2
from Object_utilities import getfeatures, getcontours, draw_result

REFERENCE_FILE = "reference.json"
TOLERANCE_PERCENT = 10  # allow 5% difference from the reference gear


def load_reference():
    with open(REFERENCE_FILE, "r") as f:
        return json.load(f)


def percent_difference(current, reference):
    if reference == 0:
        return 0
    return (abs(current - reference) / reference )* 100


def compare_to_reference(features, reference):
   
    for key in reference:
        diff = percent_difference(features[key], reference[key])
        if diff > TOLERANCE_PERCENT:
            reason = f"{key.upper()} OUTSIDE TOLERANCE ({diff:.1f}% off)"
            return "DEFECTIVE", reason

    return "GOOD", ""


reference = load_reference()

cap = cv2.VideoCapture(0)

print("Inspecting... Press Q to quit.")

while True:
    ok, frame = cap.read()
    if not ok:
        print("Failed to read from webcam.")
        break

    contour = getcontours(frame)

    if contour is not None:
        features = getfeatures(contour)
        result, reason = compare_to_reference(features, reference)
        frame = draw_result(frame, contour, features, result, reason)
    else:
        cv2.putText(
            frame, "No object detected",
            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2
        )

    cv2.imshow("Object Inspection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


