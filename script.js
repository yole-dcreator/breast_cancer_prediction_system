/* Breast Cancer Prediction System - JavaScript */

document.addEventListener('DOMContentLoaded', function() {
    console.log('✓ Page loaded. Ready for predictions.');
    
    // Get form element
    const form = document.getElementById('predictionForm');
    
    // Add event listener to form submission
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
});

/**
 * Handle form submission
 * @param {Event} event - Form submit event
 */
async function handleFormSubmit(event) {
    event.preventDefault();
    
    // Get all input values
    const formData = new FormData(document.getElementById('predictionForm'));
    const data = {
        mean_radius: parseFloat(formData.get('mean_radius')),
        mean_texture: parseFloat(formData.get('mean_texture')),
        mean_perimeter: parseFloat(formData.get('mean_perimeter')),
        mean_area: parseFloat(formData.get('mean_area')),
        mean_smoothness: parseFloat(formData.get('mean_smoothness'))
    };
    
    // Validate inputs
    if (!validateInputs(data)) {
        return;
    }
    
    // Disable button and show spinner
    const predictBtn = document.getElementById('predictBtn');
    const btnText = document.getElementById('btnText');
    const spinner = document.getElementById('spinner');
    
    predictBtn.disabled = true;
    btnText.classList.add('hidden');
    spinner.classList.remove('hidden');
    
    try {
        // Make prediction request
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            displayResults(result);
            hideErrorSection();
        } else {
            displayError(result.error);
        }
    } catch (error) {
        console.error('Error:', error);
        displayError('An error occurred while making the prediction. Please try again.');
    } finally {
        // Re-enable button and hide spinner
        predictBtn.disabled = false;
        btnText.classList.remove('hidden');
        spinner.classList.add('hidden');
    }
}

/**
 * Validate input values
 * @param {Object} data - Form data
 * @returns {boolean} - True if valid
 */
function validateInputs(data) {
    // Check for required fields
    if (isNaN(data.mean_radius) || isNaN(data.mean_texture) || 
        isNaN(data.mean_perimeter) || isNaN(data.mean_area) || 
        isNaN(data.mean_smoothness)) {
        displayError('Please enter valid numbers in all fields.');
        return false;
    }
    
    // Check for positive values
    if (data.mean_radius <= 0) {
        displayError('Mean Radius must be a positive number.');
        return false;
    }
    
    if (data.mean_texture < 0 || data.mean_perimeter < 0 || 
        data.mean_area < 0 || data.mean_smoothness < 0) {
        displayError('All feature values must be non-negative.');
        return false;
    }
    
    if (data.mean_smoothness > 1) {
        displayError('Mean Smoothness should be between 0 and 1.');
        return false;
    }
    
    return true;
}

/**
 * Display prediction results
 * @param {Object} result - Prediction result from API
 */
function displayResults(result) {
    console.log('Results received:', result);
    
    // Show results section
    const resultsSection = document.getElementById('resultsSection');
    resultsSection.style.display = 'block';
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    // Update diagnosis
    const diagnosis = result.diagnosis;
    const diagnosisCard = document.getElementById('diagnosisCard');
    const diagnosisElement = document.getElementById('diagnosis');
    const diagnosisSubtext = document.getElementById('diagnosisSubtext');
    
    // Clear previous classes
    diagnosisCard.classList.remove('benign', 'malignant');
    
    if (diagnosis === 'Benign') {
        diagnosisCard.classList.add('benign');
        diagnosisElement.textContent = '✓ Benign';
        diagnosisElement.style.color = '#27ae60';
        diagnosisSubtext.textContent = 'The tumor is likely benign (non-cancerous).';
    } else {
        diagnosisCard.classList.add('malignant');
        diagnosisElement.textContent = '✗ Malignant';
        diagnosisElement.style.color = '#e74c3c';
        diagnosisSubtext.textContent = 'The tumor is likely malignant (cancerous).';
    }
    
    // Update confidence level
    const confidence = result.confidence;
    const confidenceElement = document.getElementById('confidence');
    const confidenceFill = document.getElementById('confidenceFill');
    
    confidenceElement.textContent = confidence + '%';
    confidenceFill.style.width = confidence + '%';
    confidenceFill.textContent = confidence + '%';
    
    // Update probabilities
    const probMalignant = result.probability_malignant * 100;
    const probBenign = result.probability_benign * 100;
    
    document.getElementById('probMalignantValue').textContent = (probMalignant).toFixed(2) + '%';
    document.getElementById('probBenignValue').textContent = (probBenign).toFixed(2) + '%';
    
    document.getElementById('probMalignant').style.width = probMalignant + '%';
    document.getElementById('probBenign').style.width = probBenign + '%';
    
    // Update input values
    const inputValues = document.getElementById('inputValues');
    inputValues.innerHTML = '';
    
    const inputs = result.input_values;
    for (const [key, value] of Object.entries(inputs)) {
        const li = document.createElement('li');
        li.textContent = `${key}: ${value.toFixed(4)}`;
        inputValues.appendChild(li);
    }
    
    // Add animation
    const resultCard = document.getElementById('resultContainer');
    resultCard.style.animation = 'fadeIn 0.5s ease';
}

/**
 * Display error message
 * @param {string} message - Error message
 */
function displayError(message) {
    console.error('Error:', message);
    
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    
    // Scroll to error
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/**
 * Hide error section
 */
function hideErrorSection() {
    const errorSection = document.getElementById('errorSection');
    errorSection.style.display = 'none';
}

/**
 * Format number to fixed decimal places
 * @param {number} value - Value to format
 * @param {number} decimals - Number of decimal places
 * @returns {string} - Formatted value
 */
function formatNumber(value, decimals = 4) {
    return parseFloat(value).toFixed(decimals);
}

/**
 * Example predictions for testing
 */
function loadExample(exampleNumber) {
    const form = document.getElementById('predictionForm');
    
    // Example predictions (based on dataset statistics)
    const examples = {
        1: {
            mean_radius: 12.5,
            mean_texture: 18.3,
            mean_perimeter: 80.5,
            mean_area: 490.2,
            mean_smoothness: 0.095
        },
        2: {
            mean_radius: 18.5,
            mean_texture: 28.1,
            mean_perimeter: 120.3,
            mean_area: 1050.5,
            mean_smoothness: 0.108
        },
        3: {
            mean_radius: 15.2,
            mean_texture: 22.5,
            mean_perimeter: 95.8,
            mean_area: 680.3,
            mean_smoothness: 0.100
        }
    };
    
    if (examples[exampleNumber]) {
        const example = examples[exampleNumber];
        document.getElementById('mean_radius').value = example.mean_radius;
        document.getElementById('mean_texture').value = example.mean_texture;
        document.getElementById('mean_perimeter').value = example.mean_perimeter;
        document.getElementById('mean_area').value = example.mean_area;
        document.getElementById('mean_smoothness').value = example.mean_smoothness;
    }
}

// Add CSS animation for fade in
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
`;
document.head.appendChild(style);

console.log('✓ JavaScript loaded successfully.');
