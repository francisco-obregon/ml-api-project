# 🚀 ML Prediction API with FastAPI & Docker

## 📌 Overview

This project showcases how to deploy a machine learning model as a real-time prediction service using FastAPI and Docker.

A trained classification model is exposed through an API endpoint, allowing users to send input data and receive predictions instantly.

---

## 🧠 Project Architecture

```
Client → FastAPI API → ML Model → Prediction
                    ↓
                   Docker
```
---

## ⚙️ Tech Stack

* Python
* FastAPI
* Scikit-learn
* Pandas
* Joblib
* Docker

---

## 📂 Project Structure

```
ml-api-project/
│
├── app/
│   ├── main.py
│   ├── model.pkl
│   ├── label_encoder.pkl
│
├── Dockerfile
├── requirements.txt
├── README.md
```

---

## 🚀 How It Works

1. A trained model (`model.pkl`) is loaded  
2. Input data is received via API  
3. Feature engineering is applied  
4. Model generates predictions  
5. Predictions are returned as JSON  

---

## 🔌 API Endpoint

### POST `/predict`

### Example Request

```json
{
  "CIF": 1000,
  "FOB": 900,
  "AJUSTE": 50,
  "CODIGO_ADUANA": 1,
  "YEAR": 2024
}
```

### Example Response

```json
{
  "prediction": "NO INSPECCION"
}
```

---

## 🐳 Run with Docker

### Build image

```bash
docker build -t ml-api .
```

### Run container

```bash
docker run -p 8000:8000 ml-api
```

### Access API

http://localhost:8000/docs

> ⚠️ Note: The API runs locally. You must run the Docker container to access it at http://localhost:8000/docs

---

## 💻 Run Locally (without Docker)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open:

http://127.0.0.1:8000/docs

---

## 🎯 Key Features

* Real-time predictions via API  
* End-to-end ML deployment  
* Containerized application with Docker  
* Reproducible and portable environment  

---

## 🧠 Skills Demonstrated

- Machine Learning Model Deployment  
- API Development with FastAPI  
- Data Validation with Pydantic  
- Feature Engineering Consistency  
- Containerization with Docker  
- End-to-End ML Workflow Design  

---

## 💼 Business Value

This project simulates a real-world deployment scenario where:

* Machine learning models are exposed as services  
* Predictions are generated on-demand  
* Systems can integrate via API calls  

---

## 👨‍💻 Author

Francisco Obregon
