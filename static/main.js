// const sendBtn = document.getElementById('send');
// const input = document.getElementById('input');
// const messages = document.getElementById('messages');

// function addMessage(text, cls){
//   const d = document.createElement('div');
//   d.className = 'msg ' + cls;
//   d.textContent = text;
//   messages.appendChild(d);
//   messages.scrollTop = messages.scrollHeight;
// }

// async function send(){
//   const msg = input.value;
//   if(!msg) return;
//   addMessage(msg, 'user');
//   input.value='';
//   const res = await fetch('/chat', {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({message: msg})});
//   const j = await res.json();
//   addMessage(j.reply, 'agent');
// }

// sendBtn.onclick = send;
// input.addEventListener('keydown', (e)=>{ if(e.key==='Enter') send(); });


const sendBtn = document.getElementById('send');
const input = document.getElementById('input');
const messages = document.getElementById('messages');

// Format text into HTML
function formatMessageText(text) {
  let formatted = text
    .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") // **bold**
    .replace(/\n/g, "<br>") // new lines
    .replace(/- /g, "• ")   // bullet points
    .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank">$1</a>'); // Markdown link

  return formatted;
}

// Append message bubble
function addMessage(text, cls) {
  const d = document.createElement('div');
  d.className = 'msg ' + cls;
  d.innerHTML = formatMessageText(text);
  messages.appendChild(d);
  messages.scrollTop = messages.scrollHeight;
}

// Send request
async function send(){
  const msg = input.value;
  if(!msg) return;

  addMessage(msg, 'user');
  input.value = '';

  try {
    const res = await fetch('/chat', {
      method: 'POST',
      headers: {'content-type':'application/json'},
      body: JSON.stringify({message: msg})
    });

    const j = await res.json();
    addMessage(j.reply, 'agent');
  } 
  catch (e) {
    addMessage("⚠️ Something went wrong. Please try again.", 'agent');
  }
}

sendBtn.onclick = send;
input.addEventListener('keydown', (e)=>{ if(e.key==='Enter') send(); });
