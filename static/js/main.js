// FNOL Agent Web Application - Main JavaScript

let currentResult = null;
let currentBatchResults = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    setupTabNavigation();
    setupSingleFileUpload();
    setupBatchFileUpload();
    setupResultsHandling();
    loadSampleDocuments();
});

// ==================== Tab Navigation ====================
function setupTabNavigation() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabPanes = document.querySelectorAll('.tab-pane');

    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const tabName = this.getAttribute('data-tab');
            
            // Remove active class from all buttons and panes
            tabBtns.forEach(b => b.classList.remove('active'));
            tabPanes.forEach(p => p.classList.remove('active'));
            
            // Add active class to clicked button and corresponding pane
            this.classList.add('active');
            document.getElementById(tabName).classList.add('active');
        });
    });
}

// ==================== Single File Upload ====================
function setupSingleFileUpload() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('singleFile');
    const fileInfo = document.getElementById('fileInfo');
    const uploadBtn = document.getElementById('uploadBtn');
    const clearBtn = document.getElementById('clearBtn');
    const fileNameSpan = document.getElementById('fileName');

    // File input change
    fileInput.addEventListener('change', function() {
        if (this.files.length > 0) {
            fileNameSpan.textContent = this.files[0].name;
            fileInfo.style.display = 'block';
        }
    });

    // Upload area drag events
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        this.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', function() {
        this.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        this.classList.remove('dragover');
        
        if (e.dataTransfer.files.length > 0) {
            fileInput.files = e.dataTransfer.files;
            fileNameSpan.textContent = e.dataTransfer.files[0].name;
            fileInfo.style.display = 'block';
        }
    });

    // Click to browse
    uploadArea.addEventListener('click', function(e) {
        if (!e.target.classList.contains('file-label') && 
            !e.target.closest('.file-label')) {
            fileInput.click();
        }
    });

    // Upload button
    uploadBtn.addEventListener('click', function() {
        if (fileInput.files.length === 0) {
            showAlert('Please select a file first', 'error');
            return;
        }

        uploadSingleFile(fileInput.files[0]);
    });

    // Clear button
    clearBtn.addEventListener('click', function() {
        fileInput.value = '';
        fileInfo.style.display = 'none';
        fileNameSpan.textContent = '';
        document.getElementById('processingIndicator').style.display = 'none';
    });
}

function uploadSingleFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    const processingIndicator = document.getElementById('processingIndicator');
    processingIndicator.style.display = 'block';

    fetch('/api/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        processingIndicator.style.display = 'none';
        
        if (data.error) {
            showAlert(data.error, 'error');
        } else {
            currentResult = data;
            displaySingleResult(data);
        }
    })
    .catch(error => {
        processingIndicator.style.display = 'none';
        showAlert('Error: ' + error.message, 'error');
    });
}

// ==================== Batch File Upload ====================
function setupBatchFileUpload() {
    const uploadArea = document.getElementById('batchUploadArea');
    const fileInput = document.getElementById('batchFiles');
    const fileInfo = document.getElementById('batchFileInfo');
    const uploadBtn = document.getElementById('batchUploadBtn');
    const clearBtn = document.getElementById('batchClearBtn');
    const fileCountSpan = document.getElementById('batchFileCount');
    const fileList = document.getElementById('batchFileList');

    // File input change
    fileInput.addEventListener('change', function() {
        updateBatchFileList();
    });

    // Upload area drag events
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        this.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', function() {
        this.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        this.classList.remove('dragover');
        
        if (e.dataTransfer.files.length > 0) {
            fileInput.files = e.dataTransfer.files;
            updateBatchFileList();
        }
    });

    // Click to browse
    uploadArea.addEventListener('click', function(e) {
        if (!e.target.classList.contains('file-label') && 
            !e.target.closest('.file-label')) {
            fileInput.click();
        }
    });

    // Upload button
    uploadBtn.addEventListener('click', function() {
        if (fileInput.files.length === 0) {
            showAlert('Please select files first', 'error');
            return;
        }

        uploadBatchFiles(fileInput.files);
    });

    // Clear button
    clearBtn.addEventListener('click', function() {
        fileInput.value = '';
        fileInfo.style.display = 'none';
        fileCountSpan.textContent = '';
        fileList.innerHTML = '';
        document.getElementById('batchProcessingIndicator').style.display = 'none';
    });
}

function updateBatchFileList() {
    const fileInput = document.getElementById('batchFiles');
    const fileInfo = document.getElementById('batchFileInfo');
    const fileCountSpan = document.getElementById('batchFileCount');
    const fileList = document.getElementById('batchFileList');

    if (fileInput.files.length > 0) {
        fileCountSpan.textContent = fileInput.files.length;
        fileList.innerHTML = '';

        Array.from(fileInput.files).forEach(file => {
            const fileItem = document.createElement('div');
            fileItem.className = 'file-item';
            fileItem.innerHTML = `
                <span>${file.name}</span>
                <span>${formatFileSize(file.size)}</span>
            `;
            fileList.appendChild(fileItem);
        });

        fileInfo.style.display = 'block';
    }
}

function uploadBatchFiles(files) {
    const formData = new FormData();
    
    Array.from(files).forEach(file => {
        formData.append('files', file);
    });

    const processingIndicator = document.getElementById('batchProcessingIndicator');
    processingIndicator.style.display = 'block';

    fetch('/api/process-batch', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        processingIndicator.style.display = 'none';
        
        if (data.error) {
            showAlert(data.error, 'error');
        } else {
            currentBatchResults = data;
            displayBatchResults(data);
        }
    })
    .catch(error => {
        processingIndicator.style.display = 'none';
        showAlert('Error: ' + error.message, 'error');
    });
}

// ==================== Sample Documents ====================
function loadSampleDocuments() {
    fetch('/api/sample-documents')
    .then(response => response.json())
    .then(data => {
        const samplesList = document.getElementById('samplesList');
        samplesList.innerHTML = '';

        if (data.samples.length === 0) {
            samplesList.innerHTML = '<p>No sample documents found</p>';
            return;
        }

        data.samples.forEach(sample => {
            const card = document.createElement('div');
            card.className = 'sample-card';
            card.innerHTML = `
                <h4>${sample.name}</h4>
                <p>Sample FNOL document for testing</p>
                <button class="btn btn-primary" onclick="processSampleDocument('${sample.name}')">
                    Process Sample
                </button>
            `;
            samplesList.appendChild(card);
        });
    })
    .catch(error => {
        console.error('Error loading samples:', error);
        document.getElementById('samplesList').innerHTML = 
            '<p>Error loading sample documents</p>';
    });
}

function processSampleDocument(filename) {
    const resultsSection = document.getElementById('resultsSection');
    resultsSection.style.display = 'block';
    
    const processingIndicator = document.createElement('div');
    processingIndicator.className = 'processing-indicator';
    processingIndicator.innerHTML = '<div class="spinner"></div><p>Processing sample document...</p>';
    resultsSection.appendChild(processingIndicator);

    fetch(`/api/process-sample/${encodeURIComponent(filename)}`)
    .then(response => response.json())
    .then(data => {
        processingIndicator.remove();
        
        if (data.error) {
            showAlert(data.error, 'error');
        } else {
            currentResult = data;
            displaySingleResult(data);
        }
    })
    .catch(error => {
        processingIndicator.remove();
        showAlert('Error: ' + error.message, 'error');
    });
}

// ==================== Results Display ====================
function setupResultsHandling() {
    const closeBtn = document.getElementById('closeResultsBtn');
    closeBtn.addEventListener('click', function() {
        document.getElementById('resultsSection').style.display = 'none';
    });
}

function displaySingleResult(data) {
    const resultsSection = document.getElementById('resultsSection');
    const singleResult = document.getElementById('singleResult');
    const batchResults = document.getElementById('batchResults');

    // Hide batch results, show single result
    batchResults.style.display = 'none';
    singleResult.style.display = 'block';
    resultsSection.style.display = 'block';

    // Populate result data
    document.getElementById('resultFileName').textContent = data.documentFile;
    
    // Set route badge with appropriate class
    const routeBadge = document.getElementById('resultRoute');
    routeBadge.textContent = data.recommendedRoute;
    routeBadge.className = 'route-badge ' + getRouteClass(data.recommendedRoute);

    document.getElementById('resultRouting').textContent = data.recommendedRoute;
    document.getElementById('resultReasoning').textContent = data.reasoning;

    // Display flags if present
    const flagsSection = document.getElementById('flagsSection');
    const resultFlags = document.getElementById('resultFlags');
    if (data.flags && data.flags.length > 0) {
        flagsSection.style.display = 'block';
        resultFlags.innerHTML = data.flags.map(flag => 
            `<span class="flag">${flag}</span>`
        ).join('');
    } else {
        flagsSection.style.display = 'none';
    }

    // Display missing fields if present
    const missingSection = document.getElementById('missingSection');
    const resultMissing = document.getElementById('resultMissing');
    if (data.missingFields && data.missingFields.length > 0) {
        missingSection.style.display = 'block';
        resultMissing.innerHTML = data.missingFields.map(field => 
            `<div class="missing-item">${field}</div>`
        ).join('');
    } else {
        missingSection.style.display = 'none';
    }

    // Display extracted fields
    displayExtractedFields(data.extractedFields);

    // Display JSON output
    const jsonOutput = document.getElementById('jsonOutput');
    jsonOutput.textContent = JSON.stringify(data, null, 2);

    // Setup field tabs
    setupFieldTabs();

    // Setup JSON buttons
    document.getElementById('copyJsonBtn').onclick = function() {
        copyToClipboard(JSON.stringify(data, null, 2));
    };

    document.getElementById('downloadJsonBtn').onclick = function() {
        downloadJSON(data, data.documentFile.replace(/\.[^.]+$/, '') + '.json');
    };
}

function displayExtractedFields(fields) {
    const fieldTabs = document.querySelectorAll('.field-tab-btn');
    const fieldsContent = document.getElementById('fieldsContent');

    fieldTabs.forEach(tab => {
        tab.addEventListener('click', function() {
            fieldTabs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');

            const section = this.getAttribute('data-section');
            displayFieldSection(fields[section] || {}, fieldsContent);
        });
    });

    // Display first section by default
    displayFieldSection(fields.policyInformation || {}, fieldsContent);
}

function displayFieldSection(fieldData, container) {
    if (Object.keys(fieldData).length === 0) {
        container.innerHTML = '<p>No data available</p>';
        return;
    }

    const rows = Object.entries(fieldData).map(([key, value]) => `
        <div class="field-row">
            <div class="field-label">${key.replace(/_/g, ' ').toTitle()}</div>
            <div class="field-value">${formatFieldValue(value)}</div>
        </div>
    `).join('');

    container.innerHTML = rows;
}

function displayBatchResults(data) {
    const resultsSection = document.getElementById('resultsSection');
    const singleResult = document.getElementById('singleResult');
    const batchResults = document.getElementById('batchResults');

    // Show batch results, hide single result
    singleResult.style.display = 'none';
    batchResults.style.display = 'block';
    resultsSection.style.display = 'block';

    // Display summary
    document.getElementById('summaryTotal').textContent = data.totalProcessed;
    document.getElementById('summaryAverage').textContent = 
        '$' + data.summary.averageDamage.toLocaleString('en-US', {maximumFractionDigits: 2});

    // Display route summary
    const routeSummary = document.getElementById('routeSummary');
    routeSummary.innerHTML = Object.entries(data.summary.byRoute).map(([route, count]) => `
        <div class="route-item"><strong>${route}:</strong> ${count}</div>
    `).join('');

    // Display flags summary
    const flagsSummary = document.getElementById('flagsSummary');
    flagsSummary.innerHTML = data.summary.allFlags.map(flag => `
        <div class="flag-item">${flag}</div>
    `).join('');

    // Display individual results
    const batchResultsList = document.getElementById('batchResultsList');
    batchResultsList.innerHTML = data.results.map((result, index) => `
        <div class="batch-result-item">
            <div class="batch-result-item-info">
                <h5>${result.documentFile}</h5>
                <p>${result.recommendedRoute}</p>
            </div>
            <span class="route-badge ${getRouteClass(result.recommendedRoute)}">
                ${result.recommendedRoute}
            </span>
        </div>
    `).join('');

    // Setup batch download buttons
    document.getElementById('downloadBatchJsonBtn').onclick = function() {
        downloadJSON(data.results, 'fnol_batch_results.json');
    };

    document.getElementById('downloadBatchCsvBtn').onclick = function() {
        downloadBatchCSV(data);
    };
}

function setupFieldTabs() {
    const fieldTabs = document.querySelectorAll('.field-tab-btn');
    fieldTabs.forEach(tab => {
        tab.classList.remove('active');
    });
    if (fieldTabs.length > 0) {
        fieldTabs[0].classList.add('active');
    }
}

// ==================== Utility Functions ====================
function getRouteClass(route) {
    const route_lower = route.toLowerCase();
    if (route_lower.includes('fast')) return 'fast-track';
    if (route_lower.includes('standard')) return 'standard';
    if (route_lower.includes('specialist')) return 'specialist';
    if (route_lower.includes('investigation')) return 'investigation';
    if (route_lower.includes('manual')) return 'manual';
    return 'standard';
}

function formatFieldValue(value) {
    if (value === null || value === undefined) return 'N/A';
    if (typeof value === 'number') {
        if (Number.isInteger(value)) return value.toLocaleString('en-US');
        if (value.toString().startsWith('$') || value.toString().includes('.')) {
            return '$' + value.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
        }
    }
    if (typeof value === 'string') return value;
    return JSON.stringify(value);
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

function showAlert(message, type = 'info') {
    // Simple alert - can be enhanced with a custom notification system
    if (type === 'error') {
        alert('Error: ' + message);
    } else {
        alert(message);
    }
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showAlert('JSON copied to clipboard!', 'success');
    }).catch(err => {
        showAlert('Failed to copy to clipboard', 'error');
    });
}

function downloadJSON(data, filename) {
    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/json;charset=utf-8,' + 
        encodeURIComponent(JSON.stringify(data, null, 2)));
    element.setAttribute('download', filename);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
}

function downloadBatchCSV(data) {
    let csv = 'Document,Claim Type,Recommended Route,Damage,Flags\n';
    
    data.results.forEach(result => {
        const doc = result.documentFile;
        const type = result.extractedFields.claimInformation?.claim_type || 'N/A';
        const route = result.recommendedRoute;
        const damage = result.extractedFields.assetDetails?.estimated_damage || 0;
        const flags = result.flags.join('; ');
        
        csv += `"${doc}","${type}","${route}",${damage},"${flags}"\n`;
    });

    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv));
    element.setAttribute('download', 'fnol_batch_summary.csv');
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
}

// Helper method for string formatting
String.prototype.toTitle = function() {
    return this.replace(/\w\S*/g, function(txt) {
        return txt.charAt(0).toUpperCase() + txt.substr(1).toLowerCase();
    });
};
