"""
Client-Side Web Speech Recognition Component for Hands-Free Voice Ingestion.
Generates an interactive HTML5/JavaScript microphone widget utilizing the
browser's native Web Speech API (`webkitSpeechRecognition` / `SpeechRecognition`).
"""


def render_voice_query_button(button_label: str = "🎙️ Ask with Voice (Hands-Free)", lang: str = "en-US") -> str:
    """
    Generate client-side HTML/JS component for live speech-to-text querying.
    Transcribes spoken words in real time without external cloud billing or server dependencies.
    """
    return f"""
    <div style="margin: 10px 0;">
        <button id="voice-btn" style="
            background: linear-gradient(135deg, #00F5D4 0%, #00B4D8 100%);
            color: #0A0F1D;
            border: none;
            padding: 10px 20px;
            font-size: 0.95rem;
            font-weight: 700;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(0, 245, 212, 0.3);
            display: inline-flex;
            align-items: center;
            gap: 8px;
        ">
            <span>{button_label}</span>
        </button>
        <span id="voice-status" style="margin-left: 12px; color: #9FB3C8; font-size: 0.9rem;"></span>
        <div id="voice-transcript" style="
            margin-top: 8px;
            padding: 8px 12px;
            background: rgba(13, 17, 23, 0.7);
            border-radius: 6px;
            border-left: 3px solid #00F5D4;
            color: #F0F6FC;
            font-size: 0.92rem;
            display: none;
        "></div>
    </div>

    <script>
    (function() {{
        const btn = document.getElementById('voice-btn');
        const status = document.getElementById('voice-status');
        const transcriptDiv = document.getElementById('voice-transcript');

        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SpeechRec) {{
            btn.disabled = true;
            status.textContent = "(Web Speech API not supported in this browser)";
            return;
        }}

        const recognition = new SpeechRec();
        recognition.lang = '{lang}';
        recognition.interimResults = false;
        recognition.maxAlternatives = 1;

        let isListening = false;

        btn.addEventListener('click', function() {{
            if (!isListening) {{
                try {{
                    recognition.start();
                    isListening = true;
                    btn.style.background = 'linear-gradient(135deg, #FF0055 0%, #FF5500 100%)';
                    btn.style.color = '#FFF';
                    status.textContent = 'Listening... Speak your vision query now!';
                }} catch(e) {{
                    console.error(e);
                }}
            }} else {{
                recognition.stop();
                isListening = false;
            }}
        }});

        recognition.onresult = function(event) {{
            const transcript = event.results[0][0].transcript;
            transcriptDiv.style.display = 'block';
            transcriptDiv.textContent = '🗣️ You asked: "' + transcript + '"';
            status.textContent = 'Speech recognized successfully!';
            btn.style.background = 'linear-gradient(135deg, #00F5D4 0%, #00B4D8 100%)';
            btn.style.color = '#0A0F1D';
            isListening = false;
        }};

        recognition.onerror = function(event) {{
            status.textContent = 'Mic status: ' + event.error;
            btn.style.background = 'linear-gradient(135deg, #00F5D4 0%, #00B4D8 100%)';
            btn.style.color = '#0A0F1D';
            isListening = false;
        }};

        recognition.onend = function() {{
            isListening = false;
            btn.style.background = 'linear-gradient(135deg, #00F5D4 0%, #00B4D8 100%)';
            btn.style.color = '#0A0F1D';
        }};
    }})();
    </script>
    """
