from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    profile = {
        "name": "MUHAMMAD ALI",
        "role": "SOFTWARE ARCHITECT & AI ENGINEER",
        "bio": "Specializing in high-concurrency systems and deep-learning integration. I bridge the gap between heavy backend logic and fluid user interfaces.",
        "email": "muhammadali.simplex@gmail.com",
        "phone": "+92 3175030074",
        "linkedin": "https://linkedin.com/in/muhammad-ali-ma619"
    }

    skills = {
        "Full Stack": ["Node.js", "React", "Flask", "Tailwind", "Next.js", "Docker"],
        "Machine Learning": ["PyTorch", "TensorFlow", "NLP", "Scikit-learn", "Keras", "LLMs"],
        "Cyber Security": ["Penetration Testing", "AES-256", "OAuth2", "SSL/TLS", "Wireshark", "Burp Suite"],
        "Infrastructure": ["AWS", "PostgreSQL", "MongoDB", "Kubernetes", "Git", "CI/CD"]
    }

    projects = [
        {
            "title": "NEURAL FACE TRACKER", 
            "cat": "AI / COMPUTER VISION", 
            "img": "neural.png", 
            "desc": "Built using OpenCV and TensorFlow, this engine performs real-time 68-point facial landmark detection. It features anti-spoofing technology and can track multiple faces in high-density crowds with sub-10ms latency."
        },
        {
            "title": "PREDICTIVE HEALTH AI", 
            "cat": "MACHINE LEARNING / DATA", 
            "img": "health.png", 
            "desc": "An advanced ML model trained on 100k+ clinical records to predict cardiovascular risks. Using Random Forest and XGBoost algorithms, it achieves 94% accuracy in early-stage diagnosis and provides feature-importance visualization."
        },
        {
            "title": "STEALTH ECOSYSTEM", 
            "cat": "CYBER SECURITY", 
            "img": "secure_chat.png", 
            "desc": "A Python-based communication tool that hides encrypted data inside standard JPEG images using Least Significant Bit (LSB) steganography. It implements RSA-2048 encryption for key exchange and AES-256 for message security."
        },
        {
            "title": "KINEMATIC ROBOT", 
            "cat": "HARDWARE / C++", 
            "img": "robot.png", 
            "desc": "Autonomous mobile robot (AMR) firmware developed in C++. It integrates LiDAR data for SLAM (Simultaneous Localization and Mapping) and uses A* algorithm for dynamic path planning in obstacle-rich environments."
        },
        {
            "title": "VETSYNC PLATFORM", 
            "cat": "MOBILE / FULLSTACK", 
            "img": "vet.png", 
            "desc": "A production-grade Flutter application integrated with Firebase. It features real-time appointment scheduling, cloud-stored medical history, and an AI chatbot for preliminary symptom analysis for pets."
        }
    ]
    return render_template('index.html', profile=profile, skills=skills, projects=projects)

if __name__ == '__main__':
    app.run(debug=True)