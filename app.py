
import os
import base64
from flask import Flask, request, jsonify, render_template_string
from google import genai

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None
MODEL = "gemini-3.5-flash-lite"

HTML = r"""
<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VISION AI</title>
<style>
*{box-sizing:border-box}
:root{
 --bg:#000000;
 --side:#000000;
 --panel:#171717;
 --text:#f5f5f5;
 --muted:#aaaaaa;
 --border:#303030;
 --hover:#212121;
 --user:#171717;
}
body.light{
 --bg:#fff;--side:#f5f5f5;--panel:#f1f1f1;
 --text:#222;--muted:#777;--border:#ddd;
 --hover:#e7e7e7;--user:#eaeaea;
}
body{margin:0;background:var(--bg);color:var(--text);
font-family:Arial,sans-serif;height:100vh;display:flex}
.sidebar{width:260px;background:var(--side);padding:18px;
display:flex;flex-direction:column;gap:10px}
.brand{font-size:23px;font-weight:bold;margin:12px 0 22px}
.sidebtn{background:transparent;color:var(--text);border:0;
text-align:left;padding:13px;border-radius:10px;cursor:pointer;font-size:15px}
.sidebtn:hover{background:var(--hover)}
.bottomside{margin-top:auto}
.main{flex:1;min-width:0;display:flex;flex-direction:column}
.top{height:62px;padding:20px 24px;border-bottom:1px solid var(--border);
font-weight:bold;display:flex;justify-content:space-between}
.messages{flex:1;overflow-y:auto;padding:25px max(20px,calc((100% - 850px)/2))}
.msg{padding:15px 18px;margin:12px 0;line-height:1.7;
white-space:pre-wrap;overflow-wrap:anywhere;border-radius:17px}
.user{background:var(--user);margin-left:12%}
.bot{background:transparent;margin-right:8%}
.thinking{display:flex;gap:7px;padding:18px}
.thinking span{width:8px;height:8px;background:var(--muted);
border-radius:50%;animation:blink 1s infinite}
.thinking span:nth-child(2){animation-delay:.2s}
.thinking span:nth-child(3){animation-delay:.4s}
@keyframes blink{0%,80%,100%{opacity:.25;transform:translateY(0)}
40%{opacity:1;transform:translateY(-5px)}}
.bottom{padding:15px 20px 22px}
.inputbox{max-width:850px;margin:auto;background:var(--panel);
border:1px solid var(--border);border-radius:25px;
display:flex;align-items:flex-end;padding:12px;gap:10px}
textarea{flex:1;background:transparent;color:var(--text);
border:0;outline:0;resize:none;font-size:16px;padding:12px;
max-height:180px;min-height:48px;font-family:inherit}
.send{background:var(--text);color:var(--bg);border:0;
border-radius:50%;width:42px;height:42px;font-size:22px;cursor:pointer}
.send:disabled{opacity:.4}
.hint{text-align:center;color:var(--muted);font-size:11px;margin-top:10px}
.msg pre{
 background:#111;
 border:1px solid #444;
 border-radius:12px;
 padding:18px;
 overflow-x:auto;
 position:relative;
}
.msg code{
 font-family:Consolas,monospace;
 color:#ddd;
}
.copy-btn{
 background:#444;
 color:white;
 border:0;
 padding:7px 12px;
 border-radius:7px;
 cursor:pointer;
 float:right;
}
.msg p{margin:10px 0}
.msg h1,.msg h2,.msg h3{margin:18px 0 10px}
.msg li{margin:6px 0}
@media(max-width:650px){
.sidebar{width:65px;padding:8px}
.brand{font-size:11px;overflow:hidden}
.sidebtn{font-size:0;padding:12px}
.main{min-width:0}
.messages{padding:12px}
}
/* VISION AI PREMIUM RESPONSIVE DESIGN */
body{
  height:100vh;
  height:100dvh;
  overflow:hidden;
}

.sidebar{
  flex-shrink:0;
  border-right:1px solid var(--border);
}

.sidebtn{
  transition:background .2s ease, transform .2s ease;
}

.sidebtn:active{
  transform:scale(.97);
}

.top{
  align-items:center;
  flex-shrink:0;
}

.messages{
  min-height:0;
  scroll-behavior:smooth;
}

.inputbox{
  box-shadow:0 8px 30px rgba(0,0,0,.22);
}

.send{
  flex-shrink:0;
  transition:transform .2s ease;
}

.send:hover{
  transform:scale(1.06);
}

#photoStudio{
  width:calc(100% - 32px);
  overflow-y:auto;
}

@media(max-width:650px){
  body{
    flex-direction:column;
    height:100dvh;
    overflow:hidden;
  }

  .sidebar{
    width:100%;
    min-height:auto;
    padding:10px;
    flex-direction:row;
    align-items:center;
    flex-wrap:wrap;
    gap:5px;
    border-right:0;
    border-bottom:1px solid var(--border);
  }

  .brand{
    width:100%;
    font-size:21px;
    margin:3px 5px 7px;
  }

  .sidebtn{
    font-size:12px;
    padding:9px 10px;
    white-space:nowrap;
  }

  .bottomside{
    margin-top:0;
    display:contents;
  }

  .bottomside > div{
    display:none;
  }

  .main{
    flex:1;
    width:100%;
    min-height:0;
  }

  .top{
    height:52px;
    padding:14px;
  }

  .messages{
    padding:12px;
    min-height:0;
  }

  .msg{
    padding:12px;
    margin:9px 0;
    font-size:15px;
  }

  .user{
    margin-left:5%;
  }

  .bot{
    margin-right:2%;
  }

  .bottom{
    padding:8px 10px 12px;
  }

  .inputbox{
    width:100%;
    padding:7px;
    border-radius:22px;
  }

  textarea{
    font-size:16px;
    padding:9px;
    min-width:0;
  }

  .hint{
    font-size:10px;
    padding:0 5px;
  }

  #photoStudio{
    width:calc(100% - 20px);
    margin:10px auto !important;
    padding:14px !important;
  }

  #photoStudio textarea{
    width:100% !important;
  }
}
.msg.user,
.user{
  display:block;
  width:fit-content;
  max-width:80%;
  margin:12px 0 12px auto;
  padding:10px 16px;
  background:#424242;
  color:#ffffff;
  border:none;
  border-radius:20px;
  font-size:15px;
  line-height:1.6;
  overflow-wrap:anywhere;
}
/* AI RESPONSE TOOLBAR */
.message-toolbar{
 display:flex;
 align-items:center;
 flex-wrap:wrap;
 gap:8px;
 margin-top:12px;
 padding-top:8px;
 position:relative;
}

.tool-btn{
 background:transparent;
 color:#b4b4b4;
 border:0;
 border-radius:8px;
 padding:7px 10px;
 font-size:13px;
 cursor:pointer;
 transition:.2s;
}

.tool-btn:hover{
 background:#303030;
 color:#fff;
}

.message-menu{
 position:absolute;
 left:0;
 bottom:40px;
 z-index:100;
 min-width:150px;
 padding:6px;
 background:#252525;
 border:1px solid #444;
 border-radius:12px;
 box-shadow:0 5px 20px rgba(0,0,0,.4);
}

.message-menu[hidden]{
 display:none;
}

.message-menu button{
 display:block;
 width:100%;
 padding:10px;
 color:#fff;
 background:transparent;
 border:0;
 border-radius:7px;
 text-align:left;
 cursor:pointer;
}

.message-menu button:hover{
 background:#383838;
}

.copy-btn{
 background:#333;
 color:#fff;
 border:0;
 border-radius:6px;
 padding:5px 9px;
 cursor:pointer;
}
</style>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/dompurify/3.2.6/purify.min.js"></script>
</head>
<body>
<aside class="sidebar">
<div class="brand">✦ VISION AI</div>
<button class="sidebtn" onclick="newChat()">＋ New Chat</button>
<button class="sidebtn" onclick="openPhotoStudio()">🎨 AI Photo Studio</button>
<button class="sidebtn" onclick="showHistory()">▤ Chat History</button>
<button class="sidebtn" onclick="alert('VISION AI - VISION Company')">ⓘ About</button>
<div class="bottomside">
<button class="sidebtn" onclick="toggleTheme()">◐ Dark / Light Mode</button>
<div style="color:var(--muted);font-size:12px;padding:12px">
VISION Company
</div>
</div>
</aside>

<main class="main">
<div class="top">
<span>VISION AI</span>
<span style="font-size:12px;color:var(--muted)">AI Assistant</span>
</div>
<div id="photoStudio" style="display:none;max-width:850px;margin:20px auto;padding:20px;background:#171717;border:1px solid #444;border-radius:18px;">
  <h2>🎨 VISION AI Photo Studio</h2>

  <p>अपनी फोटो चुनें:</p>

  <input type="file" id="photoFile" accept="image/*">

  <div style="margin-top:15px;">
    <img id="photoPreview" style="display:none;width:100%;max-width:350px;border-radius:15px;">
  </div>

  <textarea id="photoPrompt" placeholder="जैसे: मेरी फोटो को 3D बना दो..." style="width:100%;height:90px;margin-top:15px;background:#222;color:white;padding:12px;border-radius:10px;"></textarea>

  <button onclick="editPhoto()" style="padding:12px 20px;margin-top:12px;background:white;color:black;border:0;border-radius:10px;cursor:pointer;">
    ✨ AI से फोटो एडिट करो
  </button>

  <div id="photoStatus" style="margin-top:15px;color:white;"></div>
</div>
<img id="photoResult" style="display:none;width:100%;max-width:350px;margin-top:15px;border-radius:15px;">

<a id="downloadPhoto" style="display:none;color:white;" download="VISION-AI-Edited.png">⬇️ फोटो डाउनलोड करें</a>
<div class="messages" id="messages">
<div class="msg bot">नमस्ते! 😊 मैं VISION AI हूँ। आज मैं आपकी क्या मदद कर सकता हूँ?</div>
</div>

<div class="bottom">
  <div class="inputbox">
    <button class="plus" onclick="openPhotoStudio()">+</button>

    <textarea id="question" rows="1"
      placeholder="Ask VISION AI..."
      onkeydown="handleKey(event)"
      oninput="this.style.height='48px';this.style.height=Math.min(this.scrollHeight,180)+'px'"></textarea>

    <button class="send" id="send" onclick="sendMessage()">↑</button>
  </div>

  <div class="hint">
    VISION AI can make mistakes. Please verify important information.
  </div>
</div>
</main>

<script>
let history=[];
let busy=false;
function openPhotoStudio(){
 const studio=document.getElementById("photoStudio");
 studio.style.display="block";
 document.getElementById("messages").style.display="none";
 document.getElementById("photoStatus").textContent="";
}

document.getElementById("photoFile").addEventListener("change",function(){
 const file=this.files[0];
 if(!file)return;

 const preview=document.getElementById("photoPreview");
 preview.src=URL.createObjectURL(file);
 preview.style.display="block";

 document.getElementById("photoStatus").textContent=
 "✅ फोटो सफलतापूर्वक अपलोड हो गई!";
});

async function editPhoto(){
 const file=document.getElementById("photoFile").files[0];
 const prompt=document.getElementById("photoPrompt").value.trim();

 if(!file){alert("पहले फोटो चुनें।");return;}
 if(!prompt){alert("फोटो में क्या बदलाव चाहिए, लिखें।");return;}

 const status=document.getElementById("photoStatus");
 status.textContent="⏳ VISION AI आपकी फोटो एडिट कर रहा है...";

 const formData=new FormData();
 formData.append("photo",file);
 formData.append("prompt",prompt);

 try{
  const response=await fetch("/edit-photo",{
   method:"POST",
   body:formData
  });

  const data=await response.json();

  if(!response.ok) throw new Error(data.error||"फोटो एडिट नहीं हुई।");

  const result=document.getElementById("photoResult");
  result.src=data.image;
const download=document.getElementById("downloadPhoto");
download.href=data.image;
download.style.display="inline-block";
  result.style.display="block";
  status.textContent="✅ आपकी फोटो तैयार है!";
 }catch(error){
  status.textContent="❌ "+error.message;
 }

}
function toggleTheme(){
 document.body.classList.toggle('light');
 localStorage.setItem('visionTheme',
 document.body.classList.contains('light')?'light':'dark');
}
if(localStorage.getItem('visionTheme')==='light'){
 document.body.classList.add('light');
}

function addMessage(text,role){
 const box=document.getElementById('messages');
 const div=document.createElement('div');
 div.className='msg '+role;
 div.innerHTML=DOMPurify.sanitize(marked.parse(text));
 box.appendChild(div);
 box.scrollTop=box.scrollHeight;
 return div;
}

function newChat(){
 history=[];
 document.getElementById('messages').innerHTML='';
 addMessage('नमस्ते! 😊 मैं VISION AI हूँ। आज मैं आपकी क्या मदद कर सकता हूँ?','bot');
}

function showHistory(){
 alert('इस चैट की History अभी सेव नहीं होती।');
}

function handleKey(e){
 if(e.key==='Enter'&&!e.shiftKey){
  e.preventDefault();
  sendMessage();
 }
}

async function sendMessage(){
 const input=document.getElementById('question');
 const button=document.getElementById('send');
 const text=input.value.trim();
 if(!text||busy)return;

 busy=true;
 button.disabled=true;
 input.value='';
 input.style.height='48px';

 addMessage(text,'user');
 history.push({role:'user',text:text});

 const box=document.getElementById('messages');
 const thinking=document.createElement('div');
 thinking.className='thinking';
 thinking.innerHTML='<span></span><span></span><span></span>';
 box.appendChild(thinking);
 box.scrollTop=box.scrollHeight;

 try{
  const response=await fetch('/chat',{
   method:'POST',
   headers:{'Content-Type':'application/json'},
   body:JSON.stringify({messages:history})
  });
  const data=await response.json();
  thinking.remove();
  if(!response.ok)throw new Error(data.error||'जवाब नहीं मिला');

  const reply=data.reply||'अभी जवाब नहीं मिला।';
  
const answer=addMessage('','bot');

let i = 0;

const typingSpeed = 1;

while(i < reply.length){
 i += 3;

 answer.innerHTML = DOMPurify.sanitize(
  marked.parse(reply.slice(0,i))
 );

 box.scrollTop = box.scrollHeight;

 await new Promise(resolve=>setTimeout(resolve,typingSpeed));
}

answer.innerHTML = DOMPurify.sanitize(marked.parse(reply));

answer.querySelectorAll('pre code').forEach(code=>{
 const pre=code.parentElement;
 const copyButton=document.createElement('button');
 copyButton.textContent='Copy';
 copyButton.className='copy-btn';

 copyButton.onclick=async()=>{
  await navigator.clipboard.writeText(code.textContent);
  copyButton.textContent='Copied!';
  setTimeout(()=>copyButton.textContent='Copy',1500);
 };

 pre.appendChild(copyButton);
});
  history.push({role:'assistant',text:reply});

 }catch(error){
  thinking.remove();
  addMessage('समस्या: '+error.message,'bot');
 }finally{
  busy=false;
  button.disabled=false;
  input.focus();
 }
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "GEMINI_API_KEY नहीं मिली।"}), 500

    try:
        data = request.get_json() or {}
        messages = data.get("messages", [])

        conversation = (
            "तुम VISION AI हो, जिसे VISION Company ने बनाया है। "
            "तुम एक मददगार, दोस्ताना और प्राकृतिक AI Assistant हो। "
            "यूज़र जिस भाषा में बात करे, उसी भाषा में जवाब दो। "
            "हिंदी, English और Hinglish समझो। "
            "सीधे सवाल का जवाब दो। बार-बार अपना परिचय मत दो। "
            "बिना वजह माफी मत मांगो। सरल और उपयोगी जवाब दो।\n\n"
        )

        for item in messages[-20:]:
            role = "यूज़र" if item.get("role") == "user" else "VISION AI"
            conversation += role + ": " + str(item.get("text", "")) + "\n"

        response = client.models.generate_content(
            model=MODEL,
            contents=conversation
        )

        return jsonify({
            "reply": response.text or "अभी जवाब नहीं मिला।"
        })

    except Exception as e:
        print("AI Error:", str(e))
        return jsonify({"error": "AI Error: " + str(e)}), 500


@app.route("/edit-photo", methods=["POST"])
def edit_photo():
    if not client:
        return jsonify({"error": "Gemini API Key नहीं मिली।"}), 500

    try:
        photo = request.files.get("photo")
        prompt = request.form.get("prompt", "").strip()

        if not photo or not prompt:
            return jsonify({"error": "फोटो और निर्देश जरूरी हैं।"}), 400

        if photo.mimetype not in ["image/jpeg", "image/png", "image/webp"]:
            return jsonify({"error": "JPG, PNG या WEBP फोटो चुनें।"}), 400

        image_bytes = photo.read()

        if len(image_bytes) > 10 * 1024 * 1024:
            return jsonify({"error": "फोटो 10 MB से छोटी रखें।"}), 400

        result = client.interactions.create(
            model="gemini-3.1-flash-image",
            input=[
                {
                    "type": "text",
                    "text": "Edit this uploaded photo according to these instructions: " + prompt
                },
                {
                    "type": "image",
                    "data": base64.b64encode(image_bytes).decode("utf-8"),
                    "mime_type": photo.mimetype
                }
            ]
        )

        if not result.output_image or not result.output_image.data:
            return jsonify({"error": "AI ने एडिटेड फोटो नहीं लौटाई।"}), 500

        return jsonify({
            "image": "data:image/png;base64," + result.output_image.data
        })

    except Exception as e:
        print("Photo Editing Error:", str(e))
        return jsonify({"error": "Photo Editing में समस्या: " + str(e)}), 500
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
