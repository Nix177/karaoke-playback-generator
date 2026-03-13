
import json
import re
import os

html_file = r"C:\Users\nicol\Downloads\Memu-S1-C-7-8HC-Charlie-Chaplin_0 (1).html"
output_file = r"C:\Users\nicol\Downloads\musique charlie\Memu-S1-C-7-8HC-Charlie-Chaplin_0 (1)_updated.html"

with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract data
match = re.search(r'(?:const|var|let)\s+data\s*=\s*(\[\[[\s\S]*?\]\]);', content)
if not match:
    print("Could not find data in HTML")
    exit(1)

data_json = match.group(1)
lyrics_data = json.loads(data_json)

# We use the build_html.py logic to create a fresh compatible file
# But since I am an agent, I will just directly overwrite the file with a clean version of the template

template = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Karaoké - {title}</title>
    <style>
        body {{ 
            background: #000; 
            color: #f8fafc; 
            font-family: 'Inter', sans-serif; 
            text-align: center; 
            height: 100vh; 
            margin:0; 
            overflow:hidden; 
            display:flex; 
            flex-direction:column; 
            background: radial-gradient(circle at center, #1e293b 0%, #0f172a 100%);
        }}
        #viewport {{ flex: 1; overflow: hidden; position: relative; }}
        #track {{ 
            padding: 50vh 0;
            transition: transform 0.6s cubic-bezier(0.2, 0, 0.2, 1); 
            will-change: transform;
            position: relative;
        }}
        .line {{ opacity: 0.3; font-size: 2.3rem; margin: 1.2rem 0; transition: all 0.5s; transform: scale(0.9); }}
        .line.active {{ 
            opacity: 1; color: #facc15; transform: scale(1.1); 
            text-shadow: 0 0 30px rgba(250, 204, 21, 0.4); 
        }}
        .syl.active {{ text-shadow: 0 0 15px #facc15; font-weight: bold; color: #fff; }}
        
        #ball {{
            position: absolute;
            width: 20px;
            height: 20px;
            background-color: #ff3b30;
            border-radius: 50%;
            box-shadow: 0 0 10px rgba(255, 59, 48, 0.8), inset -2px -2px 6px rgba(0,0,0,0.3);
            z-index: 100;
            pointer-events: none;
            opacity: 0;
            will-change: transform;
            transform: translate3d(-100px, -100px, 0);
        }}
        #ball.visible {{ opacity: 1; transition: opacity 0.3s; }}
        
        #controls {{ position: fixed; bottom: 30px; width: 100%; display: flex; justify-content: center; gap: 15px; opacity: 0.1; transition: 0.6s; z-index: 1000; }}
        #controls:hover {{ opacity: 1; }}
        button {{ background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); color: white; padding: 10px 18px; border-radius: 30px; cursor: pointer; backdrop-filter: blur(10px); }}
        
        #countdown {{ position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); font-size: 15rem; color: #facc15; opacity: 0; display: block; font-weight: 900; pointer-events:none; z-index: 50; transition: opacity 0.3s; }}
        #countdown.visible {{ opacity: 0.6; }}
    </style>
</head>
<body>
    <div id="countdown"></div>
    <div id="ball"></div>
    <div id="viewport"><div id="track"></div></div>
    <div id="controls">
        <button onclick="audio.currentTime -= 5">⏪ 5s</button>
        <button id="playBtn">⏯️ Play/Pause</button>
        <button id="toggleBallBtn">🔴 Balle: ON</button>
        <button onclick="audio.currentTime += 5">⏩ 5s</button>
    </div>
    <audio id="player" src="{audio_src}"></audio>
    <script>
        const lyricsData = {data_json};
        const audio = document.getElementById('player');
        const track = document.getElementById('track');
        const ball = document.getElementById('ball');
        const countdownEl = document.getElementById('countdown');
        const toggleBallBtn = document.getElementById('toggleBallBtn');

        window.ballEnabled = true;
        toggleBallBtn.onclick = () => {
            window.ballEnabled = !window.ballEnabled;
            toggleBallBtn.innerHTML = window.ballEnabled ? "🔴 Balle: ON" : "⚪ Balle: OFF";
            if (!window.ballEnabled) ball.classList.remove('visible');
        };
        
        let currentLineIndex = -1;
        const lineElements = [];
        const allSyllablesFlat = [];

        // Build UI
        lyricsData.forEach((line, lIdx) => {{
            const div = document.createElement('div');
            div.className = 'line';
            div.id = 'line-' + lIdx;
            line.forEach((s, sIdx) => {{
                const span = document.createElement('span');
                span.className = 'syl';
                span.id = `syl-${{lIdx}}-${{sIdx}}`;
                span.innerHTML = s.text + (s.space_after ? ' ' : '');
                div.appendChild(span);
                if (s.time > 0) {{
                    allSyllablesFlat.push({{ time: s.time, element: span, lineIndex: lIdx, sylIndex: sIdx }});
                }}
            }});
            track.appendChild(div);
            lineElements.push(div);
        }});

        function cacheSyllablePositions() {{
            allSyllablesFlat.forEach(item => {{
                const rect = item.element.getBoundingClientRect();
                item.cachedX = rect.left + (rect.width / 2);
                item.cachedY = rect.top - 20;
            }});
        }}

        function updateLinePosition(index) {{
            if (index < 0 || index >= lineElements.length) return;
            const activeLine = lineElements[index];
            const offset = activeLine.offsetTop;
            track.style.transform = `translateY(-${{offset}}px)`;
            lineElements.forEach((el, i) => {{
                el.classList.toggle('active', i === index);
            }});
            setTimeout(cacheSyllablePositions, 300);
        }}

        function update() {{
            const now = audio.currentTime;
            
            // Countdown (First syllable time based)
            let firstTime = allSyllablesFlat.length > 0 ? allSyllablesFlat[0].time : 999;
            const diff = firstTime - now;
            if (diff > 0 && diff <= 3) {{
                countdownEl.innerText = Math.ceil(diff);
                countdownEl.classList.add('visible');
            } else {{
                countdownEl.classList.remove('visible');
            }}

            // Find active
            let activeSyl = null;
            for (let i = allSyllablesFlat.length - 1; i >= 0; i--) {{
                if (now >= allSyllablesFlat[i].time) {{
                    activeSyl = allSyllablesFlat[i];
                    break;
                }}
            }}

            if (activeSyl) {{
                if (activeSyl.lineIndex !== currentLineIndex) {{
                    currentLineIndex = activeSyl.lineIndex;
                    updateLinePosition(currentLineIndex);
                }}
                
                lyricsData[currentLineIndex].forEach((_, sIdx) => {{
                    const span = document.getElementById(`syl-${{currentLineIndex}}-${{sIdx}}`);
                    span.classList.toggle('active', sIdx <= activeSyl.sylIndex);
                }});
                
                if (window.ballEnabled !== false) {
                    ball.classList.add('visible');
                    ball.style.transform = `translate3d(${{activeSyl.cachedX}}px, ${{activeSyl.cachedY}}px, 0)`;
                } else {
                    ball.classList.remove('visible');
                }
            }} else {{
                ball.classList.remove('visible');
                if (currentLineIndex === -1 && lineElements.length > 0) {{
                    currentLineIndex = 0;
                    updateLinePosition(0);
                }}
            }}
            requestAnimationFrame(update);
        }}

        document.getElementById('playBtn').onclick = () => {{
            if (audio.paused) audio.play(); else audio.pause();
        }};
        
        audio.onplay = () => {{
            cacheSyllablePositions();
            requestAnimationFrame(update);
        }};
        
        window.onresize = cacheSyllablePositions;
        
        // Start
        setTimeout(() => {{
            updateLinePosition(0);
        }}, 500);
    </script>
</body>
</html>
"""

final_html = template.replace("{title}", "Charlie Chaplin Updated") \
                     .replace("{audio_src}", "Memu-S1-C-7-8HC-Charlie-Chaplin_0.mp3") \
                     .replace("{data_json}", data_json)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Updated HTML created: {{output_file}}")
