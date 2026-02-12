from flask import Flask, jsonify
from flask_cors import CORS
import random
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Functions to generate random IP addresses and other data
def generate_random_ip():
    return f"{random.randint(192, 223)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

def generate_contributing_factors():
    factors = [
        "Unusual login attempts", "High data transfer", "Suspicious network activity",
        "Multiple failed logins", "Access outside normal hours"
    ]
    return random.sample(factors, k=random.randint(1, 3))

def generate_recommendation():
    recommendations = [
        "Investigate immediately", "Monitor closely", "Restrict access",
        "Review logs", "Block IP"
    ]
    return random.choice(recommendations)

# Mock threat prediction function
def predict_threats(num_ips=8):  # Default to 8 IPs to match previous behavior
    threats = []
    for _ in range(num_ips):
        ip = generate_random_ip()
        risk_score = random.uniform(10, 50)
        is_anomaly = random.random() > 0.3
        risk_class = "High" if risk_score > 40 else "Medium" if risk_score > 25 else "Low"
        factors = generate_contributing_factors()
        recommendation = generate_recommendation()
        
        threat = {
            "ipAddress": ip,
            "riskScore": round(risk_score, 2),
            "isAnomaly": is_anomaly,
            "riskClass": risk_class,
            "contributingFactors": factors,
            "recommendation": recommendation
        }
        threats.append(threat)
    return threats

# API endpoint
@app.route('/api/predict-threats', methods=['GET'])
def get_threats():
    threats = predict_threats()
    time.sleep(1)  # Simulate processing delay
    return jsonify(threats)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)