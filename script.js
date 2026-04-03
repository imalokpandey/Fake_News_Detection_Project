document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyzeBtn');
    const clearBtn = document.getElementById('clearBtn');
    const newsInput = document.getElementById('newsInput');
    const resultSection = document.getElementById('resultSection');
    const verdictText = document.getElementById('verdictText');
    const resultMessage = document.getElementById('resultMessage');
    const confidenceValue = document.getElementById('confidenceValue');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');

    // Status indicators
    const statusPing = document.getElementById('statusPing');
    const statusDot = document.getElementById('statusDot');

    // API Configuration
    const API_URL = 'http://localhost:3000/api/check-news';

    analyzeBtn.addEventListener('click', async () => {
        const text = newsInput.value.trim();

        if (!text) {
            // Shake effect could be added here
            newsInput.focus();
            return;
        }

        // UI Loading State
        setLoading(true);
        resultSection.classList.add('hidden');

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text })
            });

            if (!response.ok) {
                throw new Error('Server error');
            }

            const data = await response.json();
            displayResult(data);

        } catch (error) {
            console.error('Error:', error);
            alert('Failed to analyze news. Please ensure the backend is running.');
        } finally {
            setLoading(false);
        }
    });

    clearBtn.addEventListener('click', () => {
        newsInput.value = '';
        resultSection.classList.add('hidden');
    });

    function setLoading(isLoading) {
        if (isLoading) {
            analyzeBtn.disabled = true;
            btnText.textContent = 'Analyzing...';
            loader.classList.remove('hidden');
        } else {
            analyzeBtn.disabled = false;
            btnText.textContent = 'Check Veracity';
            loader.classList.add('hidden');
        }
    }

    function displayResult(data) {
        resultSection.classList.remove('hidden');

        const isReal = data.label === 'REAL';
        const confidencePercent = (data.confidence * 100).toFixed(1);

        if (isReal) {
            // Real News Styling (Emerald/Green)
            verdictText.textContent = 'Real News';
            verdictText.className = 'font-semibold text-lg tracking-tight text-emerald-400';

            statusPing.className = 'animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75';
            statusDot.className = 'relative inline-flex rounded-full h-3 w-3 bg-emerald-500';

            resultMessage.textContent = 'This content appears to be authentic based on our analysis.';
        } else {
            // Fake News Styling (Rose/Red)
            verdictText.textContent = 'Fake News';
            verdictText.className = 'font-semibold text-lg tracking-tight text-rose-500';

            statusPing.className = 'animate-ping absolute inline-flex h-full w-full rounded-full bg-rose-400 opacity-75';
            statusDot.className = 'relative inline-flex rounded-full h-3 w-3 bg-rose-500';

            resultMessage.textContent = 'Caution: This content shows strong indicators of being fabricated.';
        }

        confidenceValue.textContent = `${confidencePercent}%`;
    }
});
