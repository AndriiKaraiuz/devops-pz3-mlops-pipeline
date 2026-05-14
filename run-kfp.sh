#!/bin/bash

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Compiling Kubeflow pipeline..."
python pipeline.py

echo "Applying Kubernetes MLOps Job..."
kubectl apply -f mlops-job.yaml

echo "Displaying Job and Pod status..."
kubectl get jobs
kubectl get pods

echo "Done."