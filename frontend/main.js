document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const submitBtn = document.getElementById('submit-btn');
    const modal = document.getElementById('result-modal');
    const closeBtn = document.querySelector('.close-modal');
    const tryAgainBtn = document.querySelector('.try-again-btn');
    const resultContent = document.getElementById('result-content');

    const toggleModal = () => {
        modal.classList.toggle('hidden');
    };

    closeBtn.addEventListener('click', toggleModal);
    tryAgainBtn.addEventListener('click', toggleModal);
    
    // Close modal if clicked outside of content
    modal.addEventListener('click', (e) => {
        if(e.target === modal) toggleModal();
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // UX: Show loading state
        const originalText = submitBtn.innerText;
        submitBtn.innerHTML = 'Analyzing...<span class="loading"></span>';
        submitBtn.disabled = true;
        
        try {
            // Collect form data into JSON object
            const formData = new FormData(form);
            const data = Object.fromEntries(formData.entries());
            
            // Handle multiple checkboxes or missing ones
            data['Have you ever had suicidal thoughts ?'] = document.getElementById('suicidal_thoughts').checked ? 'Yes' : 'No';
            
            // Numeric casting
            const numericFields = ['Age', 'Academic Pressure', 'CGPA', 'Work/Study Hours', 'Study Satisfaction', 'Financial Stress'];
            numericFields.forEach(field => {
                if(data[field]) data[field] = parseFloat(data[field]);
            });

            // Make API request
            const response = await fetch('/api/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if(result.status === 'success') {
                const isDepressed = result.prediction === 1;
                
                let html = '<h2>Assessment Result</h2>';
                
                if (isDepressed) {
                    html += `
                        <div class="result-status status-high">
                            ⚠️ High Risk Detected
                        </div>
                        <p style="color: #cbd5e1; margin-bottom: 1.5rem;">
                            Based on your inputs, our model indicates a higher likelihood of depressive symptoms. 
                            Please remember that this is not a clinical diagnosis. We strongly encourage you to reach out to a mental health professional or a campus counselor.
                        </p>
                    `;
                } else {
                    html += `
                        <div class="result-status status-low">
                            ✅ Low Risk Detected
                        </div>
                        <p style="color: #cbd5e1; margin-bottom: 1.5rem;">
                            Our model indicates a lower likelihood of depressive symptoms. Remember to maintain healthy habits, prioritize your sleep, and seek support whenever you feel overwhelmed.
                        </p>
                    `;
                }
                
                resultContent.innerHTML = html;
                toggleModal();
            } else {
                alert('Error processing request: ' + result.message);
            }

        } catch (error) {
            console.error(error);
            alert('Could not connect to the server.');
        } finally {
            // Revert UX
            submitBtn.innerText = originalText;
            submitBtn.disabled = false;
        }
    });

});
