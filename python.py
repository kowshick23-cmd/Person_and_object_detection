import cv2
import urllib.request
import numpy as np
from ultralytics import YOLO
import concurrent.futures

# Load YOLOv8 model (pre-trained on COCO dataset)
model = YOLO("yolov8n.pt")  # lightweight version for real-time use

url = 'http://10.145.191.165/capture'

def run1():
    """Show live video feed"""
    try:
        cv2.namedWindow("Live Transmission", cv2.WINDOW_AUTOSIZE)
        while True:
            try:
                img_resp = urllib.request.urlopen(url, timeout=5)
                imgnp = np.array(bytearray(img_resp.read()), dtype=np.uint8)
                im = cv2.imdecode(imgnp, -1)
                
                if im is None:
                    print("Error: Could not decode image from camera")
                    continue

                cv2.imshow('Live Transmission', im)
                key = cv2.waitKey(5)
                if key == ord('q'):
                    break
            except Exception as e:
                print(f"Error in live feed: {e}")
                break
                
    except Exception as e:
        print(f"Error setting up live feed window: {e}")
    finally:
        cv2.destroyAllWindows()


def run2():
    """Show object detection"""
    try:
        cv2.namedWindow("Detection", cv2.WINDOW_AUTOSIZE)
        while True:
            try:
                img_resp = urllib.request.urlopen(url, timeout=5)
                imgnp = np.array(bytearray(img_resp.read()), dtype=np.uint8)
                im = cv2.imdecode(imgnp, -1)
                
                if im is None:
                    print("Error: Could not decode image from camera")
                    continue

                # Run YOLOv8 inference
                results = model.predict(im, imgsz=640, conf=0.5, verbose=False)
                annotated_frame = results[0].plot()  # draw boxes

                cv2.imshow('Detection', annotated_frame)
                key = cv2.waitKey(5)
                if key == ord('q'):
                    break
            except Exception as e:
                print(f"Error in detection: {e}")
                break
                
    except Exception as e:
        print(f"Error setting up detection window: {e}")
    finally:
        cv2.destroyAllWindows()


if __name__ == '__main__':
    print("started")
    try:
        with concurrent.futures.ThreadPoolExecutor() as executor:
            f1 = executor.submit(run1)
            f2 = executor.submit(run2)
            
            # Wait for both functions to complete and get any exceptions
            try:
                f1.result()
            except Exception as e:
                print(f"Live feed thread error: {e}")
                
            try:
                f2.result()
            except Exception as e:
                print(f"Detection thread error: {e}")
                
    except Exception as e:
        print(f"Main execution error: {e}")
    
    print("Program finished")
