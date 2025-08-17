import cv2
import numpy as np

# Store clicked points
points = []

# Scale factor for displaying (change if needed)
DISPLAY_WIDTH = 1200

def mouse_click(event, x, y, flags, param):
    global points, img_display, scale_x, scale_y

    if event == cv2.EVENT_LBUTTONDOWN:
        # Map click back to original resolution
        orig_x = int(x * scale_x)
        orig_y = int(y * scale_y)
        points.append((orig_x, orig_y))

        # Draw on display image
        cv2.circle(img_display, (x, y), 5, (0, 0, 255), -1)
        cv2.imshow("Image", img_display)

        if len(points) == 2:
            p1, p2 = points
            # Pixel distance (Euclidean)
            pixel_dist = np.linalg.norm(np.array(p1) - np.array(p2))
            print(f"Pixel Distance: {pixel_dist:.2f} px")

            # Ask for real-world distance
            real_dist = float(input("Enter real distance in meters between points: "))

            # Calculate GSD
            gsd = real_dist / pixel_dist
            print(f"GSD: {gsd:.6f} meters/pixel")

            # Draw line (on display only)
            disp_p1 = (int(p1[0] / scale_x), int(p1[1] / scale_y))
            disp_p2 = (int(p2[0] / scale_x), int(p2[1] / scale_y))
            cv2.line(img_display, disp_p1, disp_p2, (0, 255, 0), 2)
            cv2.imshow("Image", img_display)


if __name__ == "__main__":
    # Load big image
    img_path = "C:/Users/dell/OneDrive/Desktop/image00025.jpg"  # change to your image path
    img = cv2.imread(img_path)

    if img is None:
        print("Error: Could not load image.")
        exit()

    h, w = img.shape[:2]
    scale = DISPLAY_WIDTH / w
    new_h = int(h * scale)
    img_display = cv2.resize(img, (DISPLAY_WIDTH, new_h))

    # Store scale ratios
    scale_x = w / DISPLAY_WIDTH
    scale_y = h / new_h

    cv2.imshow("Image", img_display)
    cv2.setMouseCallback("Image", mouse_click)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
