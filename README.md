# Customer Data Pipeline

## Overview
This project implements a data ingestion pipeline using FastAPI, Flask, and PostgreSQL.

Flask service provides customer data.  
FastAPI service fetches and processes the data.  
PostgreSQL is used to store the data.  
Docker is used to run all services together.  

This project demonstrates how data flows from one service to another and is stored in a database.

## Repository Link
https://github.com/asawariijadhav/customer-data-pipeline

## Architecture
Flask API -> FastAPI (Ingestion Service) -> PostgreSQL

## Tech Stack
Python 3.10+  
FastAPI  
Flask  
SQLAlchemy  
PostgreSQL  
Docker and Docker Compose  

## Project Structure
backend-assignment/  
mock-server (flask-server)  
pipeline-service  
docker-compose.yml  
README.md  

## How to Run

Clone repository  
git clone https://github.com/asawariijadhav/customer-data-pipeline  
cd backend-assignment  

Start services  
docker-compose up --build  

Wait for services to start  

Flask runs on http://localhost:5000  
FastAPI runs on http://localhost:8000  

## API Endpoints

### Ingest Data
POST /api/ingest  

Run using PowerShell  
Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/ingest  

Response  
status: success  
records_processed: 2  

### Get Customers (Pagination)
GET /api/customers?page=1&limit=5  

Example  
http://localhost:8000/api/customers?page=1&limit=5  

Returns paginated customer data  

## Key Features
Data ingestion from external API  
Docker-based multi-service setup  
PostgreSQL integration  
Pagination using offset and limit  
Clean API responses  

## Challenges and Solutions

Database not ready at startup  
Used time.sleep to delay initialization  

Table not found error  
Used Base.metadata.create_all to create tables  

Datetime serialization issue  
Converted datetime values to string  

## Author
Asawari Jadhav  

## Summary
This project demonstrates backend API development, data pipeline implementation, database integration, and Docker-based deployment.