// DOM Elements
const uploadForm = document.getElementById('uploadForm');
const fileInput = document.getElementById('fileInput');
const ratioSlider = document.getElementById('ratioSlider');
const ratioValue = document.getElementById('ratioValue');
const submitBtn = document.getElementById('submitBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultsSection = document.getElementById('resultsSection');
const fileInfo = document.getElementById('fileInfo');
const summaryText = document.getElementById('summaryText');
const errorAlert = document.getElementById('errorAlert');

// Update ratio value display
ratioSlider.addEventListener('input', function() {
    ratioValue.textContent = `${this.value}%`;
});

// Handle form submission
uploadForm.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const file = fileInput.files[0];
    const ratio = ratioSlider.value / 100; // Convert to decimal
    
    if (!file) {
        showError('Silakan pilih file terlebih dahulu.');
        return;
    }

    // Validate file size (10MB)
    if (file.size > 10 * 1024 * 1024) {
        showError('File terlalu besar. Maksimal 10MB.');
        return;
    }

    // Validate file type
    const allowedTypes = ['application/pdf', 
                         'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                         'text/plain'];
    if (!allowedTypes.includes(file.type)) {
        showError('Format file tidak didukung. Gunakan PDF, DOCX, atau TXT.');
        return;
    }

    await uploadAndSummarize(file, ratio);
});

async function uploadAndSummarize(file, ratio) {
    try {
        // Show loading state
        setLoading(true);
        hideError();

        const formData = new FormData();
        formData.append('file', file);
        
        // Send request to API
        const response = await fetch('/summarize_file?ratio=' + ratio, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Terjadi kesalahan pada server.');
        }

        const data = await response.json();
        
        if (data.status === 'success') {
            displayResults(data);
        } else {
            throw new Error(data.detail || 'Gagal membuat ringkasan.');
        }

    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
    } finally {
        setLoading(false);
    }
}

function displayResults(data) {
    // Update file info
    fileInfo.innerHTML = `
        <div class="col-md-6">
            <strong>File:</strong> ${data.filename}<br>
            <strong>Tipe:</strong> ${data.file_type.split('/')[1].toUpperCase()}
        </div>
        <div class="col-md-6">
            <strong>Kata Asli:</strong> ${data.original_word_count}<br>
            <strong>Kata Ringkasan:</strong> ${data.summary_word_count}<br>
            <strong>Rasio Kompresi:</strong> ${(data.compression_ratio * 100).toFixed(1)}%
        </div>
    `;

    // Format summary text with proper paragraphs
    const formattedSummary = data.summary
        .split('\n\n')
        .map(paragraph => `<p>${paragraph}</p>`)
        .join('');
    
    summaryText.innerHTML = formattedSummary;

    // Show results section
    resultsSection.classList.remove('d-none');
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

function setLoading(isLoading) {
    if (isLoading) {
        submitBtn.disabled = true;
        loadingSpinner.classList.remove('d-none');
        submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Memproses...';
    } else {
        submitBtn.disabled = false;
        loadingSpinner.classList.add('d-none');
        submitBtn.innerHTML = 'Buat Ringkasan';
    }
}

function showError(message) {
    errorAlert.textContent = message;
    errorAlert.classList.remove('d-none');
    resultsSection.classList.add('d-none');
}

function hideError() {
    errorAlert.classList.add('d-none');
}

function copySummary() {
    const text = summaryText.textContent;
    navigator.clipboard.writeText(text).then(() => {
        alert('Ringkasan berhasil disalin ke clipboard!');
    }).catch(err => {
        console.error('Gagal menyalin teks: ', err);
    });
}

function downloadSummary() {
    const text = summaryText.textContent;
    const filename = `ringkasan_${new Date().getTime()}.txt`;
    
    const blob = new Blob([text], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

function resetForm() {
    uploadForm.reset();
    ratioValue.textContent = '30%';
    resultsSection.classList.add('d-none');
    hideError();
    fileInput.value = '';
}