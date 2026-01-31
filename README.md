# 🔍 Semantic Search using Endee Vector Database

## 📌 Project Overview

This project implements a semantic search system using the Endee vector database.
Unlike traditional keyword-based search, this system retrieves results based on semantic similarity, allowing users to search text by meaning.
The project demonstrates a practical AI/ML workflow using text embeddings + vector similarity search, making it suitable for real-world applications like FAQ search, document search, and knowledge retrieval.

## ❓ Problem Statement

Keyword-based search systems often fail to capture the true intent of a user’s query.
For example, searching “AI learning” may not return relevant results if exact keywords are missing.

This project solves that problem by:

Converting text into vector embeddings

Storing them in a vector database (Endee)

Retrieving the most semantically similar text for a given query

## 🧠 Technical Approach

1.Load text data from a file

2.Convert each text into a numerical embedding using a pre-trained sentence transformer

3.Store embeddings in an Endee index

4.Convert user query into an embedding

5.Perform vector similarity search using Endee

6.Display the most relevant results


## 🏗️ System Architecture

Text Data
   
↓

Embedding Model

↓

Endee Vector Database

↓

Similarity Search
   
↓

Relevant Text Results

## 🛠️ Tech Stack

Python

Endee Vector Database

Sentence Transformers

YAML (for configuration)

## ⚙️ Setup Instructions

### 1️⃣ Start Endee Server

Endee must be running locally before executing the Python scripts.

        docker compose up -d

The Endee server will be available at:

        http://localhost:8080

### 2️⃣ Install Dependencies

pip install -r requirements.txt

### 3️⃣ Store Data in Endee

    python src/store_data.py

### 4️⃣ Run Semantic Search

    python src/search.py
    Enter a query when prompted:
    Enter your search query: machine

## 🧩 How Endee is Used

Endee is used as the vector database to:

Create a vector index

Store embeddings along with metadata

Perform fast similarity search using cosine distance

The Python SDK communicates with the 

Endee server over HTTP to manage indexes and queries.