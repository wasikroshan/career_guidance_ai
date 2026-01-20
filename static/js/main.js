// Chat Widget Functionality
function toggleChat() {
    const chatBody = document.getElementById('chatBody');
    if (chatBody.style.display === 'none') {
        chatBody.style.display = 'flex';
    } else {
        chatBody.style.display = 'none';
    }
}

function sendMessage() {
    const input = document.getElementById('chatInput');
    const query = input.value.trim();
    
    if (!query) return;
    
    // Display user message
    appendMessage('user', query);
    input.value = '';
    
    // Send to server
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ query: query })
    })
    .then(response => response.json())
    .then(data => {
        let responseText = data.message;
        
        // Format response based on type
        if (data.data) {
            if (Array.isArray(data.data)) {
                responseText += '\n• ' + data.data.join('\n• ');
            } else if (typeof data.data === 'object') {
                responseText += '\n' + JSON.stringify(data.data, null, 2);
            }
        }
        
        appendMessage('bot', responseText);
    })
    .catch(error => {
        appendMessage('bot', 'Sorry, I encountered an error. Please try again.');
        console.error('Error:', error);
    });
}

function appendMessage(sender, text) {
    const messagesContainer = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${sender}`;
    messageDiv.innerHTML = `
        <div class="message-content">
            ${sender === 'bot' ? '🤖 ' : '👤 '}
            ${text.replace(/\n/g, '<br>')}
        </div>
    `;
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Allow Enter key to send message
document.addEventListener('DOMContentLoaded', function() {
    const chatInput = document.getElementById('chatInput');
    if (chatInput) {
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    }
});

// Animate progress bars on page load
document.addEventListener('DOMContentLoaded', function() {
    const progressBars = document.querySelectorAll('.progress-fill');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0';
        setTimeout(() => {
            bar.style.width = width;
        }, 300);
    });
});

// Form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;
    
    const requiredFields = form.querySelectorAll('[required]');
    let isValid = true;
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.classList.add('error');
            isValid = false;
        } else {
            field.classList.remove('error');
        }
    });
    
    return isValid;
}

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});