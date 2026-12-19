const chatBody = document.getElementById('chatBody');
const messagesEl = document.getElementById('messages');
const form = document.getElementById('chatForm');
const inputEl = document.getElementById('userInput');
const newChatBtn = document.getElementById('newChatBtn');
const clearChatBtn = document.getElementById('clearChatBtn');

let sessionId = 'session_' + Date.now().toString(36);
let typingEl = null;

function generateSessionId() {
  return 'session_' + Date.now().toString(36) + '_' + Math.random().toString(36).slice(2, 8);
}

function scrollToBottom() {
  chatBody.scrollTop = chatBody.scrollHeight;
}

function addMessage(role, text) {
  const div = document.createElement('div');
  div.className = 'msg ' + role;
  div.textContent = text;
  messagesEl.appendChild(div);
  scrollToBottom();
}

function clearMessages() {
  messagesEl.innerHTML = '';
  if (typingEl) {
    typingEl.remove();
  }
}

function showTyping() {
  typingEl = document.createElement('div');
  typingEl.className = 'typing';
  typingEl.innerHTML = '<span></span><span></span><span></span>';
  messagesEl.appendChild(typingEl);
  scrollToBottom();
}

function hideTyping() {
  if (typingEl) {
    typingEl.remove();
    typingEl = null;
  }
}

function sendMessage() {
  const text = inputEl.value.trim();
  if (!text) return;

  inputEl.value = '';
  addMessage('user', text);

  showTyping();

  fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: text, session_id: sessionId })
  })
    .then(function (response) {
      return response.json().then(function (data) {
        if (!response.ok) {
          throw new Error(data.error || 'Request failed');
        }
        return data;
      });
    })
    .then(function (data) {
      hideTyping();
      if (data.reply) {
        addMessage('bot', data.reply);
      }
    })
    .catch(function () {
      hideTyping();
      addMessage('error', 'Sorry, something went wrong. Please try again.');
    });
}

function resetChat() {
  clearMessages();
  sessionId = generateSessionId();
  scrollToBottom();
}

form.addEventListener('submit', function (event) {
  event.preventDefault();
  sendMessage();
});

inputEl.addEventListener('keydown', function (event) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
});

newChatBtn.addEventListener('click', resetChat);
clearChatBtn.addEventListener('click', resetChat);
