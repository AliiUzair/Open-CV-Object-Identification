
# Real-Time Object Inspection using OpenCV

A real-time computer vision project that uses **OpenCV** and a webcam to inspect objects based on their geometric features.

The system detects an object, extracts its **area, perimeter, width, height, and center position**, and compares these measurements with a predefined reference object. It then classifies the object as **GOOD** or **DEFECTIVE**.

## Features

* Real-time webcam inspection
* Object contour detection
* Geometric feature extraction
* Reference-based comparison
* Configurable tolerance
* GOOD / DEFECTIVE classification
* Displays inspection results directly on the camera feed
* Shows the reason when an object is classified as defective

## How It Works

1. Capture a frame from the webcam.
2. Convert the frame to grayscale.
3. Apply Gaussian blur and thresholding.
4. Detect the object's contour.
5. Extract object features:

   * Area
   * Perimeter
   * Width
   * Height
   * Center X
   * Center Y
6. Compare the detected features with the values stored in `reference.json`.
7. If the difference is within the allowed tolerance, the object is classified as **GOOD**.
8. Otherwise, it is classified as **DEFECTIVE**.

The comparison uses a percentage-difference calculation, with a default tolerance of **10%**.

## Project Structure

```text
object-inspection/
│
├── Comparer.py
├── Object_Defection.py
├── reference.json
├── requirements.txt
└── README.md
```

## Requirements

* Python 3.x
* OpenCV
* Webcam

Install the required Python package:

```bash
pip install opencv-python
```

Or install from `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Reference Object

The `reference.json` file contains the measurements of a known good object.

Example:

```json
{
    "area": 5000,
    "perimeter": 300,
    "width": 100,
    "height": 50,
    "Center_x": 320,
    "Center_y": 240
}
```

Replace these values with the measurements of your actual reference object.

## Running the Project

Run:

```bash
python Comparer.py
```

A webcam window will open and start inspecting objects.

Press **Q** to stop the program.

## Output

The camera feed displays:

* Area
* Perimeter
* Width
* Height
* Center position
* Inspection result
* Reason for rejection, if defective

Example:

```text
AREA: 5000
PERIMETER: 300
WIDTH: 100
HEIGHT: 50
Center x,y:320,240
RESULT: GOOD
```

If a measurement exceeds the allowed tolerance:

```text
RESULT: DEFECTIVE
REASON: AREA OUTSIDE TOLERANCE
```

## Tolerance

The tolerance can be changed in `Comparer.py`:

```python
TOLERANCE_PERCENT = 10
```

For example:

```python
TOLERANCE_PERCENT = 5
```

allows only a 5% difference from the reference measurements.

## Future Improvements

* Support multiple reference objects
* Improve object detection under different lighting conditions
* Add image saving for defective objects
* Add a graphical user interface
* Add inspection statistics and reports
* Support industrial cameras
* Add machine learning-based defect detection

## License

This project is open source and available under the MIT License.
