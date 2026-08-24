import cv2

def getcontours(img):
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(9,9),2)
    res,thresh = cv2.threshold(blur,127,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
    contours,hierarchy = cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    return max(contours,key=cv2.contourArea)

def getfeatures(contour):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour,closed=True)
    #Rotated rectangle
    (x1,y1),(w,h),(angle) = cv2.minAreaRect(contour)
    w,h = max(w,h),min(w,h)
    M = cv2.moments(contour)
    x = int(M["m10"]/M["m00"])
    y = int(M["m01"]/M["m00"])


    features = {
        "area": round(area, 2),
        "perimeter": round(perimeter, 2),
        "width": round(w, 2),
        "height": round(h, 2),
        "Center_x" : x,
        "Center_y" :y 
    }
    return features
def draw_result(frame, contour, features, result, reason=""):
  
    color = (0, 255, 0) if result == "GOOD" else (0, 0, 255)  # green or red
 
    cv2.drawContours(frame, [contour], -1, color, 2)
 
    lines = [
        f"AREA: {features['area']}",
        f"PERIMETER: {features['perimeter']}",
        f"WIDTH: {features['width']}",
        f"HEIGHT: {features['height']}",
        f"Center x,y:{features['Center_x']},{features['Center_y']}",
        f"RESULT: {result}",
    ]
    if reason:
        lines.append(f"REASON: {reason}")
 
    y = 30
    for line in lines:
        cv2.putText(frame, line, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        y += 25
 
    return frame
