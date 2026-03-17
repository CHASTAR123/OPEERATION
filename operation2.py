import cv2
import numpy as np


image = cv2.imread('images/zunio.png')
grayimg = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imwrite('gray.png', grayimg)
cv2.imshow('grayimg', grayimg)
cv2.waitKey()

image = cv2.imread('images/zunio.png')
print(image.shape)
r,c = image.shape[:2]
for i in range(r):
    for j in range(c):
        image[i, j] = sum(image[i,j])*0.3
        
cv2.imwrite('gray1.png', grayimg)
cv2.imshow('grayimg', grayimg)
cv2.waitKey()

image = cv2.imread('images/zunio.png')

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(image, 100, 200)
cv2.imwrite('coloredge.png', edges)
cv2.imshow('colored edge', edges)
cv2.waitKey()
edges = cv2.Canny(gray, 100, 200)
cv2.imwrite('edge.png', edges)
cv2.imshow('edge', edges)
cv2.waitKey()
gray = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
cv2.imwrite('hsv.png', gray)
cv2.imshow('HSV', gray)
cv2.waitKey()

