# HealthCost – Health Insurance Cost Prediction

## Project Overview

HealthCost merupakan proyek akademik Sains Data yang bertujuan memprediksi biaya asuransi kesehatan berdasarkan karakteristik individu menggunakan algoritma Random Forest Regressor.

Proyek ini mencakup pengolahan data, analisis data, pengembangan model machine learning, evaluasi model, deployment, serta optimasi performa aplikasi.

## Project Objectives

- Menganalisis faktor-faktor yang berkaitan dengan biaya asuransi kesehatan.
- Mengembangkan model prediksi menggunakan Random Forest Regressor.
- Mengimplementasikan model machine learning ke dalam aplikasi.
- Menguji dan mengoptimalkan performa layanan API.

## Dataset

Dataset menggunakan enam variabel input:

- Age (usia)
- Sex (jenis kelamin)
- BMI (Body Mass Index)
- Children (jumlah anak)
- Smoker (status merokok)
- Region (wilayah)

Target prediksi: charges (biaya asuransi kesehatan).

### Dataset Summary

- Original dataset: 1,338 records
- After data cleaning: 1,337 records
- Training data: 1,069 records
- Testing data: 268 records

## Methodology

1. Data Cleaning
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Model Development
5. Model Evaluation
6. Model Deployment
7. Load Testing and Performance Optimization

## Machine Learning Model

- Algorithm: Random Forest Regressor
- Number of trees: 300
- Random state: 42
- Training and testing split: 80:20

## Model Evaluation

| Evaluation Metric | Result |
|---|---:|
| MAE | 2,548.33 |
| RMSE | 4,624.99 |
| R² Score | 0.8836 |

The model explains approximately 88.36% of the variance in insurance charges on the test dataset.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- FastAPI
- Docker
- Nginx
- Locust

## Deployment Architecture

Streamlit → Nginx Load Balancer → FastAPI Replicas → Machine Learning Model

## Performance Optimization

- Container Scaling
- Load Balancing
- Health Check
- CPU Resource Optimization
- Load Testing

## Load Testing Results

Performance testing was conducted using Locust with 100 virtual users and three FastAPI replicas.

| Performance Metric | Before Optimization | After Optimization |
|---|---:|---:|
| CPU Limit per Replica | 0.50 Core | 1.00 Core |
| Average Prediction Response | 2,154.42 ms | 1,092.10 ms |
| P95 Response Time (Prediction) | 7,600 ms | 2,800 ms |
| Throughput | 42.44 RPS | 78.54 RPS |
| Failure Rate | 0% | 0% |

CPU resource optimization reduced the P95 prediction response time by approximately 63.16% and improved overall API throughput.

## Academic Information

- University: Universitas Teknologi Yogyakarta
- Study Program: Data Science
- Course: Teknik Pengembangan Model
- Project Type: Academic Group Project and Individual Development

## Portfolio

Nur Salsabiyla Arzi

[LinkedIn](https://www.linkedin.com/in/nur-salsabiyla-arzi-600b76390/)

## Repository Status

This repository serves as an academic project portfolio, presenting project documentation, selected source code, model evaluation, and performance testing results.

The evaluation and performance results are based on previously documented experiments. The complete dataset and trained model are not currently included, so the application cannot be reproduced directly from this repository.
