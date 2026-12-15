# 🏋️ Gym Forge AI — AI Powered Real Time Gym Trainer

An AI-powered workout assistant that uses computer vision and pose estimation to track exercises in real time, count repetitions, monitor joint angles and form metrics, and deliver proactive AI voice coaching.

The project uses **MediaPipe Pose Landmarker** for real-time body-pose detection and custom exercise-specific state machines to analyze workout movements and provide live voice feedback.

---

## 🚀 Live Demo

👉 **Try Gym Forge AI (Live App):**  
https://streamlit.app

🌐 **Project Showcase Website:**  
https://netlify.app

---

## ✨ Features

- 🧍 Real-time 33-point pose detection
- 🔢 Automatic repetition and set counting
- 🏋️ Multiple exercise support with visual preview cards
- 📊 Real-time biomechanical metrics (knee angle, elbow angle, back alignment, depth & balance)
- 👤 User authentication and session management
- 💾 Persistent workout history
- 🤖 Proactive AI-powered coaching (Groq LLM)
- 🎙️ Real-time voice feedback (gTTS audio pipeline)
- 🖥️ Interactive dark-mode Streamlit interface with WebRTC streaming
- 📅 User-wise workout data tracking

---

## 🏋️ Supported Exercises

The trainer currently supports 5 core exercises:

- **Squats** – Tracks knee angle, back angle, and squat depth status
- **Biceps Curls (Dumbbell)** – Monitors elbow angle, shoulder stability, and swing detection
- **Lunges** – Evaluates front knee angle, torso angle, and balance status
- **Push-ups** – Checks elbow angle, body alignment, and hip position
- **Shoulder Press** – Tracks elbow angle, overhead arm extension, and back arch

Each exercise uses dedicated landmark geometry and movement-phase logic to validate form and count accurate repetitions.

---

## 🧠 How It Works

The application follows a real-time computer-vision and AI coaching pipeline:

```text
Webcam (Streamlit-WebRTC)
   ↓
Video Stream
   ↓
Pose Detection (MediaPipe)
   ↓
33 Body Landmarks
   ↓
Exercise Detector (Angles & Form Rules)
   ↓
Rep / Set Tracking
   ↓
Workout Metrics
   ↓
AI / Voice Feedback (Groq + gTTS)
```

The live camera feed is processed frame-by-frame to detect body landmarks. These landmarks are analyzed by exercise-specific detectors to validate posture, count completed repetitions, and trigger spoken voice coaching cues.

---

## 🛠️ Tech Stack

### Programming
- Python

### Computer Vision & AI
- MediaPipe
- OpenCV
- Pose Estimation
- Exercise Movement Analysis

### Application & Web
- Streamlit
- Streamlit-WebRTC
- HTML / CSS (Netlify Landing Page)

### AI / Voice
- Groq LLM
- gTTS (Text-to-Speech)

### Data
- SQLite
- Pandas

### Development
- Git
- GitHub
- VS Code

---

## 📂 Project Structure

```text
ai-powered-real-time-gym-trainer/
│
├── GymForge_AI/
│   ├── .streamlit/
│   │   └── config_toml                 # Custom dark theme configuration
│   │
│   ├── core/
│   │   └── base_exercise.py            # Base class & shared vector angle math
│   │
│   ├── detectors/
│   │   ├── biceps_curl.py              # Biceps Curl detector
│   │   ├── lunges.py                   # Lunge detector
│   │   ├── pushup.py                   # Push-up detector
│   │   ├── shoulder_press.py           # Shoulder Press detector
│   │   └── squat.py                    # Squat detector
│   │
│   ├── ml_models/
│   │   └── pose_landmarker_full.task   # MediaPipe Pose Landmarker model
│   │
│   ├── services/
│   │   ├── auth/                       # User authentication & login wall
│   │   ├── coaching/                   # Groq LLM coach, TTS & voice pipeline
│   │   ├── config/                     # Workout & exercise configuration
│   │   ├── persistence/                # SQLite workout repository
│   │   ├── state/                      # Session state management
│   │   ├── tracking/                   # Live rep/set & metric synchronization
│   │   ├── ui/                         # Custom CSS & font loaders
│   │   └── vision/                     # WebRTC video processor & GPU manager
│   │
│   ├── static/
│   │   ├── exercises/                  # Exercise preview card images
│   │   ├── AdobeClean.otf              # Custom UI font
│   │   └── style.css                   # Dark charcoal & neon accent styling
│   │
│   ├── main.py                         # Main Streamlit application entry point
│   └── requirements.txt                # Python dependencies
│
├── LandingPage/
│   ├── IMG/                            # Landing page exercise visuals
│   ├── video/                          # Demo workout recording
│   ├── index.html                      # Showcase website markup
│   └── style.css                       # Showcase website styling
│
├── packages.txt                        # System dependencies for cloud deployment
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com
cd ai-powered-real-time-gym-trainer
```

### 2. Create a virtual environment
Using Python:
```bash
python -m venv .venv
```
Activate it on Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
python -m pip install -r "GymForge_AI/requirements.txt"
```

### 4. Configure environment variables
Create a `.env` file in the project root and add your Groq API key:
```env
GROQ_API_KEY=your_api_key_here
```
Never commit your `.env` file or API keys to GitHub.

### 5. Run the application
```bash
streamlit run "GymForge_AI/main.py"
```
The application will start locally and open in your browser at `http://localhost:8501`.

---

## 🔐 Security

Sensitive files and credentials are excluded from version control using `.gitignore`.

Do not upload:
- `.env`
- `.venv/`
- `*.db`
- API keys
- Personal credentials

---

## 🎯 Project Goals

The goal of **Gym Forge AI** is to combine:

**Computer Vision + AI + Fitness**

to create an interactive workout assistant capable of understanding exercise movements, validating posture, and guiding users with real-time voice coaching.

---

## 🔮 Future Improvements

- 📈 Advanced workout analytics and progress charts
- 🧠 Improved exercise form detection and tempo tracking
- ⚡ More accurate repetition tracking
- 🏃 Additional exercises (plank timer, jumping jacks, lateral raises)
- 📱 Mobile-friendly camera interface
- 🗣️ Conversational two-way AI coaching
- 📊 Personalized workout recommendations
- ☁️ Cloud-based workout history synchronization
- 🏆 Progress streak and achievement system

---

## 👨‍💻 Author

**Ramu Akula**  
AI/ML Developer | Python & Computer Vision Developer

- **GitHub:** [@ramuakula-git](https://github.com)
- **LinkedIn:** [Ramu Akula](https://linkedin.com)
- **Email:** ramuakulaaa@gmail.com

---

## ⭐ If you like this project

"Enjoyed exploring this AI workflow? Leave a ⭐ on GitHub—it helps others discover the repo!"
