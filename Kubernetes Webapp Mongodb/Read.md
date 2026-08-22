# Kubernetes WebApp-MongoDB Project

This project contains a simple Kubernetes setup for running a MongoDB database and a sample web application that connects to it.

## Project structure

- `mongo-secret.yaml` — stores MongoDB credentials as a Kubernetes Secret
- `mongo-config.yaml` — stores the MongoDB service URL as a ConfigMap
- `mongo.yaml` — deploys MongoDB and exposes it through a Service
- `webapp.yaml` — deploys the web app and exposes it via a NodePort Service

## Components

### 1. MongoDB Secret
The `mongo-secret` Secret defines the database user and password:

- username: `mongouser`
- password: `mongopassword`

These values are base64-encoded in the manifest and are referenced by the MongoDB and web app deployments.

### 2. MongoDB ConfigMap
The `mongo-config` ConfigMap stores:

- `mongo-url: mongo-service`

This is used by the web app to connect to the Mongo service inside the cluster.

### 3. MongoDB Deployment and Service
The MongoDB deployment creates a single replica using the official Mongo image:

- image: `mongo:5.0`
- container port: `27017`

The service named `mongo-service` selects the Mongo pod and exposes port `27017`.

### 4. Web App Deployment and Service
The web app deployment uses:

- image: `nanajanashia/k8s-demo-app:v1.0`
- container port: `3000`

It reads the user and password from the Secret and the database URL from the ConfigMap.

The service named `webapp-service` is exposed as a `NodePort` on port `30100`, so the app can be accessed externally.

## Deployment steps

Run the following commands from the project folder:

```bash
kubectl apply -f mongo-secret.yaml
kubectl apply -f mongo-config.yaml
kubectl apply -f mongo.yaml
kubectl apply -f webapp.yaml
```

## Access the app

After the services are running, open the app in a browser using:

```bash
http://localhost:30100
```

## Useful checks

To verify the resources:

```bash
kubectl get pods
kubectl get svc
kubectl get deployments
```

To inspect logs:

```bash
kubectl logs deployment/mongo-deployment
kubectl logs deployment/webapp-deployment
```

## Notes

- The app uses environment variables injected from the Secret and ConfigMap.
- `mongo-service` is the internal service DNS name used by the web app to talk to MongoDB.
- The app is exposed externally through the NodePort service on port `30100`.
