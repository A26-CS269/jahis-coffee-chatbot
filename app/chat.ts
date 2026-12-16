interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

interface ChatRequest {
  message: string;
  history: ChatMessage[];
}

interface ChatResponse {
  reply: string;
  detail?: string;
}

const chatBox = document.getElementById('chatBox') as HTMLDivElement;
const userInput = document.getElementById('userInput') as HTMLInputElement;
const sendBtn = document.getElementById('sendBtn') as HTMLButtonElement;

let chatHistory: ChatMessage[] = [];

function formatText(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\n/g, '<br>');
}

function appendMessage(text: string, isUser: boolean): HTMLDivElement {
  const div = document.createElement('div');
  div.className = `message ${isUser ? 'user-msg' : 'bot-msg'}`;
  div.innerHTML = isUser ? text.replace(/</g, '&lt;') : formatText(text);
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
  return div;
}

async function sendMessage(): Promise<void> {
  const message = userInput.value.trim();
  if (!message) return;

  appendMessage(message, true);
  userInput.value = '';
  sendBtn.disabled = true;

  const loadingDiv = appendMessage('Barista sedang meracik jawaban...', false);

  try {
    const payload: ChatRequest = {
      message,
      history: chatHistory,
    };

    const res = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    const data: ChatResponse = await res.json();
    loadingDiv.remove();

    if (res.ok) {
      appendMessage(data.reply, false);
      chatHistory.push({ role: 'user', content: message });
      chatHistory.push({ role: 'assistant', content: data.reply });
    } else {
      appendMessage(`Maaf, terjadi gangguan: ${data.detail || 'Error server'}`, false);
    }
  } catch {
    loadingDiv.remove();
    appendMessage('Gagal terhubung ke server chatbot.', false);
  } finally {
    sendBtn.disabled = false;
    userInput.focus();
  }
}

// Ekspos fungsi ke global window agar bisa dipanggil atribut onclick di HTML
(window as unknown as Record<string, unknown>).sendMessage = sendMessage;
(window as unknown as Record<string, unknown>).sendQuick = (text: string) => {
  userInput.value = text;
  sendMessage();
};