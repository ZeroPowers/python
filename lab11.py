import cv2
import numpy as np

def process_image(input_path, output_path):

    original_image = cv2.imread(input_path)

    new_width = 500
    height, width = original_image.shape[:2]
    aspect_ratio = new_width / float(width)
    new_height = int(height * aspect_ratio)
    resized_image = cv2.resize(original_image, (new_width, new_height))

    grayscale_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)

    threshold_value = np.mean(grayscale_image)
    _, binary_image = cv2.threshold(grayscale_image, threshold_value, 255, cv2.THRESH_BINARY)

    min_threshold = 0.25 * threshold_value
    max_threshold = 0.75 * threshold_value
    edges = cv2.Canny(binary_image, min_threshold, max_threshold)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    contour_image = np.zeros_like(edges)
    cv2.drawContours(contour_image, contours, -1, (255), thickness=1)

    cv2.imwrite(output_path, contour_image)

input_image_path = ":\Users\Vlad\Desktop\ImageCM.png"
output_image_path = ":\Users\Vlad\Desktop\ModifiedImageCM.png"
process_image(input_image_path, output_image_path)