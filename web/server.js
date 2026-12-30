// This is a simple Node.js server that proxies requests to the Go service
require("dotenv").config();

const express = require("express");

const app = express();

app.use(express.json());
app.use(express.static("."));

// Get the Go service URL from environment variables
const GO_SERVICE_URL = process.env.GO_SERVICE_URL;

// Handle ticket creation requests
app.post("/api/tickets", async (req, res) => {
  try {
    const { name, email, subject, description } = req.body;

    if (!name || !email || !subject || !description) {
      return res.status(400).json({
        error: "All ticket fields are required."
      });
    }

    // Forward the request to the Go service
    const response = await fetch(`${GO_SERVICE_URL}/api/tickets`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        name,
        email,
        subject,
        description
      }),
      signal: AbortSignal.timeout(5000)
    });

    // Parse the response from the Go service
    const result = await response.json();

    if (!response.ok) {
      return res.status(response.status).json(result);
    }

    return res.status(201).json(result);

  } catch (error) {
    console.error("Ticket service error:", error.message);

    return res.status(502).json({
      error: "Support service is temporarily unavailable."
    });
  }
});

// Start the server
const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
