from flask import Flask, render_template, request, redirect, url_for, Response, session
import cv2
import numpy as np
import winsound

winsound.Beep(1000,400)
app = Flask(__name__)
app.secret_key = "pothole_secret"


net = cv2.dnn.readNet("pothole-yolov3-tiny.weights", "pothole-yolov3-tiny.cfg")

with open("obj.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]

layer_names = net.getLayerNames()
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]


users = {}


streaming = False
CONFIDENCE_THRESHOLD = 0.25
NMS_THRESHOLD = 0.3


MOBILE_CAM_URL = "http://100.83.168.65:8080/video"

# ---------------- ROUTES ---------------- #
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/detection")
def detection():
    return render_template("detection.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        users[request.form["name"]] = {
            "phone": request.form["phone"],
            "password": request.form["password"]
        }
        return redirect(url_for("signin"))
    return render_template("signup.html")

@app.route("/signin", methods=["GET", "POST"])
def signin():
    if request.method == "POST":
        name = request.form["name"]
        password = request.form["password"]
        if name in users and users[name]["password"] == password:
            session["user"] = name
            return redirect(url_for("stream"))
        return redirect(url_for("signup"))
    return render_template("signin.html")

@app.route("/stream")
def stream():
    if "user" not in session:
        return redirect(url_for("signin"))
    return render_template("stream.html")

# ---------------- VIDEO STREAM ---------------- #
def gen_frames():
    global streaming
    cap = cv2.VideoCapture(MOBILE_CAM_URL)

    if not cap.isOpened():
        print("❌ Cannot open mobile camera")
        return

    while streaming:
        ret, frame = cap.read()
        if not ret:
            break

        # 🔧 PREPROCESSING (IMPORTANT)
        frame = cv2.resize(frame, (640, 480))
        frame = cv2.GaussianBlur(frame, (5, 5), 0)

        height, width, _ = frame.shape

        blob = cv2.dnn.blobFromImage(
            frame, 0.00392, (416, 416),
            (0, 0, 0), swapRB=True, crop=False
        )

        net.setInput(blob)
        outs = net.forward(output_layers)

        boxes, confidences, class_ids = [], [], []

        for out in outs:
            for detection in out:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]

                if confidence > CONFIDENCE_THRESHOLD:
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)

                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)

                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)

        indexes = cv2.dnn.NMSBoxes(
            boxes, confidences,
            CONFIDENCE_THRESHOLD, NMS_THRESHOLD
        )

        if len(indexes) > 0:
            for i in indexes.flatten():
                x, y, w, h = boxes[i]
                label = classes[class_ids[i]]
                conf = confidences[i]

                cv2.rectangle(frame, (x, y), (x + w, y + h),
                              (0, 255, 0), 2)

                cv2.putText(frame,
                            f"{label} {conf:.2f}",
                            (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7, (0, 255, 0), 2)
                winsound.Beep(1000,400)

        ret, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n")

    cap.release()

# ---------------- CONTROLS ---------------- #
@app.route("/start_stream")
def start_stream():
    global streaming
    streaming = True
    return Response(gen_frames(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")

@app.route("/stop_stream")
def stop_stream():
    global streaming
    streaming = False
    return render_template("stream.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

# ---------------- RUN ---------------- #
if __name__ == "__main__":
    app.run()
