# Shopify ZIP Code-Based Pricing Demo

A lightweight, headless integration connecting a Shopify storefront to a custom Python backend to dynamically display location-based product pricing. 

This project was built to demonstrate rapid prototyping, API integration, and headless commerce concepts using AI-assisted development tools.

## 🏗️ Architecture Overview

Rather than building a heavy, monolithic Shopify App for a single UI element, this solution utilizes a decoupled microservices architecture:

1. **Frontend (Shopify Custom Liquid):** A lightweight HTML/JavaScript snippet injected directly into the Shopify Product Template. It captures user input and handles DOM manipulation asynchronously.
2. **Networking (Ngrok):** An Ngrok secure tunnel exposes the local Python development server to the public internet, allowing the Shopify storefront to route `POST` requests to the local environment.
3. **Backend (FastAPI):** A high-performance Python API that processes the incoming request, validates the payload, applies the business logic (pricing rules), and returns a JSON response.

## 🚀 How It Works (The Data Flow)

1. The customer enters a ZIP code into the input field on the Shopify product page and clicks "Check Price".
2. A Vanilla JavaScript event listener intercepts the click, prevents page reload, and sends an asynchronous `fetch()` POST request containing the ZIP code and Product ID to the public Ngrok URL.
3. Ngrok routes the payload to the local FastAPI server running on port 8000.
4. FastAPI evaluates the ZIP code against the hardcoded pricing dictionary.
5. The API returns a JSON success object containing the calculated price.
6. The frontend JavaScript parses the JSON and dynamically updates the UI to display the new price.

## 🧪 Test Data

The backend is currently configured with the following hardcoded pricing rules for demonstration purposes:

| ZIP Code | Estimated Price |
| :--- | :--- |
| **75028** | $1,499 |
| **10001** | $1,699 |
| **90210** | $1,799 |
| *Any other* | $1,999 (Fallback) |
