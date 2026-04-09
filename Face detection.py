import cv2

# 1. Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# 2. Initialize the webcam (0 is the default camera)
cap = cv2.VideoCapture(0)

print("Press 'q' to quit the application.")

while True:
    # Read the frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break

    # 3. Convert to grayscale (Haar Cascades work better on gray images)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 4. Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # 5. Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(frame, 'Face Detected', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    # Display the output
    cv2.imshow('Face Detection App', frame)

    # Break loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the capture and close windows
cap.release()
cv2.destroyAllWindows()
   output:Since this is a live video application, the output is a real-time window.
The Window: A live feed from your webcam opens.
The Detection: Whenever a human face appears, a blue rectangle is drawn around it instantly.
The Exit: The program stops and the window closes once you press the 'q' key.
  
