"use strict";
const chatBox = document.getElementById('chatBox');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
let chatHistory = [];
function formatText(text) {
    return text
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');
}
function appendMessage(text, isUser) {
    const div = document.createElement('div');
    div.className = `message ${isUser ? 'user-msg' : 'bot-msg'}`;
    div.innerHTML = isUser ? text.replace(/</g, '&lt;') : formatText(text);
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
    return div;
}
async function sendMessage() {
    const message = userInput.value.trim();
    if (!message)
        return;
    appendMessage(message, true);
    userInput.value = '';
    sendBtn.disabled = true;
    const loadingDiv = appendMessage('Barista sedang meracik jawaban...', false);
    try {
        const payload = {
            message,
            history: chatHistory,
        };
        const res = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
        });
        const data = await res.json();
        loadingDiv.remove();
        if (res.ok) {
            appendMessage(data.reply, false);
            chatHistory.push({ role: 'user', content: message });
            chatHistory.push({ role: 'assistant', content: data.reply });
        }
        else {
            appendMessage(`Maaf, terjadi gangguan: ${data.detail || 'Error server'}`, false);
        }
    }
    catch {
        loadingDiv.remove();
        appendMessage('Gagal terhubung ke server chatbot.', false);
    }
    finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}
// Ekspos fungsi ke global window agar bisa dipanggil atribut onclick di HTML
window.sendMessage = sendMessage;
window.sendQuick = (text) => {
    userInput.value = text;
    sendMessage();
};
