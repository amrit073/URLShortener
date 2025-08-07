document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('shortenForm');
    const urlInput = document.getElementById('urlInput');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const loadingDiv = document.getElementById('loading');
    const shortUrlInput = document.getElementById('shortUrl');
    const originalUrlSpan = document.getElementById('originalUrl');
    const copyBtn = document.getElementById('copyBtn');
    const errorMessage = document.getElementById('errorMessage');

    // Form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const url = urlInput.value.trim();
        
        if (!url) {
            showError('Please enter a URL');
            return;
        }

        // Validate URL format
        try {
            new URL(url);
        } catch {
            showError('Please enter a valid URL');
            return;
        }

        await shortenUrl(url);
    });

    // Copy button functionality
    copyBtn.addEventListener('click', function() {
        shortUrlInput.select();
        shortUrlInput.setSelectionRange(0, 99999); // For mobile devices
        
        try {
            navigator.clipboard.writeText(shortUrlInput.value).then(() => {
                showCopySuccess();
            });
        } catch (err) {
            // Fallback for older browsers
            document.execCommand('copy');
            showCopySuccess();
        }
    });

    async function shortenUrl(url) {
        showLoading();
        hideError();
        hideResult();

        try {
            const response = await fetch('/shorten', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url: url })
            });

            const data = await response.json();

            if (response.ok) {
                showResult(data.short_url, url);
            } else {
                showError(data.detail || 'Failed to shorten URL');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('Network error. Please try again.');
        } finally {
            hideLoading();
        }
    }

    function showLoading() {
        loadingDiv.classList.remove('hidden');
        form.style.opacity = '0.5';
        form.style.pointerEvents = 'none';
    }

    function hideLoading() {
        loadingDiv.classList.add('hidden');
        form.style.opacity = '1';
        form.style.pointerEvents = 'auto';
    }

    function showResult(shortUrl, originalUrl) {
        shortUrlInput.value = shortUrl;
        originalUrlSpan.textContent = originalUrl;
        resultDiv.classList.remove('hidden');
        
        // Scroll to result
        resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function hideResult() {
        resultDiv.classList.add('hidden');
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorDiv.classList.remove('hidden');
        
        // Scroll to error
        errorDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function hideError() {
        errorDiv.classList.add('hidden');
    }

    function showCopySuccess() {
        const originalText = copyBtn.innerHTML;
        copyBtn.innerHTML = '<span class="copy-icon">✅</span>Copied!';
        copyBtn.style.background = '#000000';
        copyBtn.style.color = '#ffffff';
        
        setTimeout(() => {
            copyBtn.innerHTML = originalText;
            copyBtn.style.background = '';
            copyBtn.style.color = '';
        }, 2000);
    }

    // Auto-focus on URL input
    urlInput.focus();

    // Clear form on page load
    form.reset();
}); 