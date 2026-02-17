from flask import Flask, render_template
import datetime

app = Flask(__name__)

# Dummy Data for Conference
EVENT_DETAILS = {
    "name": "Google Cloud Future 2026",
    "date": "February 20, 2026",
    "location": "Moscone Center, San Francisco, CA",
    "description": "A one-day deep dive into the future of cloud computing, AI, and scalable infrastructure."
}

# 8 Talks + 1 Lunch Break
SCHEDULE = [
    {
        "id": 1,
        "time": "09:00 AM - 10:00 AM",
        "title": "Keynote: The Age of Agentic AI",
        "speakers": [
            {"first_name": "Sundar", "last_name": "Pichai", "linkedin": "https://www.linkedin.com/in/sundarpichai/"}
        ],
        "category": "Keynote",
        "description": "Opening remarks on the state of Google Cloud and the new era of Agentic AI.",
        "type": "talk"
    },
    {
        "id": 2,
        "time": "10:00 AM - 10:45 AM",
        "title": "Mastering Kubernetes Autopilot",
        "speakers": [
            {"first_name": "Kelsey", "last_name": "Hightower", "linkedin": "https://www.linkedin.com/in/kelseyhightower/"},
            {"first_name": "Alice", "last_name": "Devops", "linkedin": "#"}
        ],
        "category": "Infrastructure",
        "description": "Best practices for running production workloads on GKE Autopilot.",
        "type": "talk"
    },
    {
        "id": 3,
        "time": "10:45 AM - 11:30 AM",
        "title": "BigQuery Omni: Analytics Across Clouds",
        "speakers": [
            {"first_name": "Felipe", "last_name": "Hoffa", "linkedin": "https://www.linkedin.com/in/hoffa/"}
        ],
        "category": "Data Analytics",
        "description": "Analyze data across Google Cloud, AWS, and Azure without moving it.",
        "type": "talk"
    },
    {
        "id": 4,
        "time": "11:30 AM - 12:15 PM",
        "title": "Vertex AI: Building GenAI Apps",
        "speakers": [
            {"first_name": "Dale", "last_name": "Markowitz", "linkedin": "https://www.linkedin.com/in/dale-markowitz/"}
        ],
        "category": "AI/ML",
        "description": "Hands-on guide to building and deploying Generative AI models using Vertex AI.",
        "type": "talk"
    },
    {
        "id": "lunch",
        "time": "12:15 PM - 01:15 PM",
        "title": "Lunch Break",
        "speakers": [],
        "category": "Break",
        "description": "Networking lunch provided at the main hall.",
        "type": "break"
    },
    {
        "id": 5,
        "time": "01:15 PM - 02:00 PM",
        "title": "Serverless 2.0 with Cloud Run",
        "speakers": [
            {"first_name": "Guillaume", "last_name": "Laforge", "linkedin": "https://www.linkedin.com/in/glaforge/"}
        ],
        "category": "Serverless",
        "description": "Deploying scalable containers in seconds with the new features of Cloud Run.",
        "type": "talk"
    },
    {
        "id": 6,
        "time": "02:00 PM - 02:45 PM",
        "title": "Security in the Mesh: Anthos Service Mesh",
        "speakers": [
            {"first_name": "Priyanka", "last_name": "Vergadia", "linkedin": "https://www.linkedin.com/in/pvergadia/"}
        ],
        "category": "Security",
        "description": "Implementing zero-trust security models using Anthos Service Mesh.",
        "type": "talk"
    },
    {
        "id": 7,
        "time": "02:45 PM - 03:30 PM",
        "title": "Modernizing Legacy Java Apps on GCP",
        "speakers": [
            {"first_name": "Josh", "last_name": "Long", "linkedin": "https://www.linkedin.com/in/joshlong/"}
        ],
        "category": "App Dev",
        "description": "Strategies for migrating and modernizing monolithic Java applications to Google Cloud.",
        "type": "talk"
    },
    {
        "id": 8,
        "time": "03:30 PM - 04:15 PM",
        "title": "Closing Keynote: The Future of Cloud",
        "speakers": [
            {"first_name": "Thomas", "last_name": "Kurian", "linkedin": "https://www.linkedin.com/in/thomas-kurian-6b27/"}
        ],
        "category": "Keynote",
        "description": "Final thoughts and roadmap for the upcoming year.",
        "type": "talk"
    }
]

@app.context_processor
def inject_now():
    return {'now': datetime.datetime.now()}

@app.route('/')
def home():
    return render_template('index.html', event=EVENT_DETAILS, schedule=SCHEDULE)

if __name__ == '__main__':
    app.run(debug=True)
