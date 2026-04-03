//
const express = require('express');
const bodyParser = require('body-parser');
const cors = require('cors');
const axios = require('axios');

const app = express();
const PORT = 3000;
const ML_SERVICE_URL = 'http://localhost:8001/predict';

// Middleware
app.use(cors());
app.use(bodyParser.json());

// Routes
app.get('/', (req, res) => {
    res.send('Backend Server is Running');
});

app.post('/api/check-news', async (req, res) => {
    try {
        const { text } = req.body;
        if (!text) {
            return res.status(400).json({ error: 'News text is required' });
        }

        // Forward to ML Service
        const response = await axios.post(ML_SERVICE_URL, { text });
        res.json(response.data);

    } catch (error) {
        console.error('Error connecting to ML service:', error.message);
        if (error.code === 'ECONNREFUSED') {
             return res.status(503).json({ error: 'ML Service is unavailable. Please try again later.' });
        }
        res.status(500).json({ error: 'Internal Server Error' });
    }
});

// Start Server
app.listen(PORT, () => {
    console.log(`Node.js server running on http://localhost:${PORT}`);
});
