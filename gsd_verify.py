import cv2
import numpy as np

# Store points
points = []
def click_event(event, x, y, flags, param):
    global points, img_display, gsd, scale
    
    if event == cv2.EVENT_LBUTTONDOWN:
        # Convert back to original image coordinates
        orig_x, orig_y = int(x / scale), int(y / scale)
        points.append((orig_x, orig_y))

        # Draw point on display (not scaled back)
        cv2.circle(img_display, (x, y), 5, (0, 0, 255), -1)
        cv2.imshow("Image", img_display)

        if len(points) == 2:
            # Pixel distance in original resolution
            dist_px = np.sqrt((points[0][0] - points[1][0])**2 +
                              (points[0][1] - points[1][1])**2)
            
            # Convert to meters
            dist_m = dist_px * gsd
            print(f"Pixel distance: {dist_px:.2f} px (original 4K)")
            print(f"Real distance: {dist_m:.2f} meters")

            # Draw line (scaled down for display only)
            p1 = (int(points[0][0] * scale), int(points[0][1] * scale))
            p2 = (int(points[1][0] * scale), int(points[1][1] * scale))
            cv2.line(img_display, p1, p2, (255, 0, 0), 2)
            cv2.imshow("Image", img_display)


if __name__ == "__main__":
    image_path =  "C:/Users/dell/OneDrive/Desktop/image00063.jpg"  # Change to your image path
    gsd = float(input("Enter GSD in meters/pixel: "))

    # Load image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not load image.")
        exit()

    # Resize to fit screen but keep aspect ratio
    max_width, max_height = 1280, 720
    h, w = img.shape[:2]
    scale = min(max_width / w, max_height / h, 1.0)
    img_display = cv2.resize(img, (int(w * scale), int(h * scale)))

    cv2.imshow("Image", img_display)
    cv2.setMouseCallback("Image", click_event)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
