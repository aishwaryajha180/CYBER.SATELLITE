// Existing fetchUrls() and populateTable() functions remain the same

document.getElementById('checkUrlForm').addEventListener('submit', async e => {
    e.preventDefault();
    const urlValue = document.getElementById('urlInput').value.trim();
    const resultDiv = document.getElementById('result');

    try {
        const response = await fetch(`http://localhost:5000/urls`); // Get all URLs
        if (!response.ok) throw new Error('API error');

        const urls = await response.json();
        // Check if URL exists in database
        const found = urls.find(u => u.url.toLowerCase() === urlValue.toLowerCase());

        if (found) {
            resultDiv.textContent = `URL is ${found.classification} (Confidence: ${found.confidence.toFixed(2)})`;
            resultDiv.style.color = found.classification === 'safe' ? 'green' : 'red';
        } else {
            resultDiv.textContent = 'URL not found in database.';
            resultDiv.style.color = 'orange';
        }
    } catch (error) {
        resultDiv.textContent = 'Error checking URL.';
        resultDiv.style.color = 'black';
        console.error(error);
    }
});

document.addEventListener('DOMContentLoaded', fetchUrls);
