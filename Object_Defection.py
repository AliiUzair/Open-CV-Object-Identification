import cv2

def getcontours(img):
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(5,5),1)
    res,thresh = cv2.threshold(blur,127,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
    contours,hierarchy = cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    return max(contours,key=cv2.contourArea)

def getfeatures(contour):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour,closed=True)
    #Rotated rectangle
    (x,y),(w,h),(angle) = cv2.minAreaRect(contour)
    w,h = max(w,h),min(w,h)
    M = cv2.moments(contour)
    cx = int(M["m10"]/M["m00"])
    cy = int(M["m01"]/M["m00"])


    features = {
        "Area" = round(area,2),
        "Perimeter" = round(perimeter,2),
        "Width" = round(w,2),
        "Height" = round(h,2),
        "Center x" = cx,
        "Center y" =cy
    }

