import json

# User's provided manual sync timings for Part 1
lyrics_data_part1 = [
    {"time": 20.29, "text": "Tu", "space_after": True},
    {"time": 20.49, "text": "as", "space_after": True},
    {"time": 20.77, "text": "l'air", "space_after": True},
    {"time": 21.06, "text": "d'un", "space_after": True},
    {"time": 21.36, "text": "va", "space_after": False},
    {"time": 21.61, "text": "ga", "space_after": False},
    {"time": 21.75, "text": "bond", "space_after": True},
    {"time": 22.49, "text": "a", "space_after": False},
    {"time": 22.77, "text": "vec", "space_after": True},
    {"time": 23.06, "text": "ton", "space_after": True},
    {"time": 23.32, "text": "grand", "space_after": True},
    {"time": 23.62, "text": "pan", "space_after": False},
    {"time": 23.91, "text": "ta", "space_after": False},
    {"time": 24.05, "text": "lon", "space_after": True},
    {"time": 24.72, "text": "ta", "space_after": True},
    {"time": 25.01, "text": "canne", "space_after": True},
    {"time": 25.3, "text": "ton", "space_after": True},
    {"time": 25.57, "text": "cha", "space_after": False},
    {"time": 25.86, "text": "peau", "space_after": True},
    {"time": 26.13, "text": "me", "space_after": False},
    {"time": 26.29, "text": "lon", "space_after": True},
    {"time": 27.01, "text": "drôle", "space_after": True},
    {"time": 27.29, "text": "de", "space_after": True},
    {"time": 27.58, "text": "bon", "space_after": False},
    {"time": 27.86, "text": "homme", "space_after": True},
    {"time": 28.95, "text": "tout", "space_after": True},
    {"time": 29.23, "text": "en", "space_after": True},
    {"time": 29.5, "text": "noir", "space_after": True},
    {"time": 29.8, "text": "et", "space_after": True},
    {"time": 30.1, "text": "blanc", "space_after": True},
    {"time": 31.48, "text": "haut", "space_after": True},
    {"time": 31.79, "text": "comme", "space_after": True},
    {"time": 32.07, "text": "trois", "space_after": True},
    {"time": 32.4, "text": "pommes", "space_after": True},
    {"time": 33.4, "text": "sur", "space_after": True},
    {"time": 33.7, "text": "le", "space_after": True},
    {"time": 33.99, "text": "grand", "space_after": True},
    {"time": 34.27, "text": "é", "space_after": False},
    {"time": 34.56, "text": "cran", "space_after": True},
    {"time": 36.02, "text": "Tes", "space_after": True},
    {"time": 36.31, "text": "vieil", "space_after": False},
    {"time": 36.59, "text": "les", "space_after": True},
    {"time": 36.88, "text": "chaus", "space_after": False},
    {"time": 37.16, "text": "sures", "space_after": True},
    {"time": 37.42, "text": "trou", "space_after": False},
    {"time": 37.57, "text": "ées", "space_after": True},
    {"time": 38.27, "text": "ves", "space_after": False},
    {"time": 38.55, "text": "te", "space_after": True},
    {"time": 38.86, "text": "courte", "space_after": True},
    {"time": 39.13, "text": "et", "space_after": True},
    {"time": 39.43, "text": "é", "space_after": False},
    {"time": 39.68, "text": "tri", "space_after": False},
    {"time": 39.83, "text": "quée", "space_after": True},
    {"time": 40.56, "text": "La", "space_after": True},
    {"time": 40.83, "text": "mous", "space_after": False},
    {"time": 41.13, "text": "ta", "space_after": False},
    {"time": 41.43, "text": "che", "space_after": True},
    {"time": 41.71, "text": "bien", "space_after": True},
    {"time": 41.94, "text": "tail", "space_after": False},
    {"time": 42.1, "text": "lée", "space_after": True},
    {"time": 42.85, "text": "do", "space_after": False},
    {"time": 43.11, "text": "de", "space_after": False},
    {"time": 43.38, "text": "li", "space_after": False},
    {"time": 43.67, "text": "nant", "space_after": True},
    {"time": 44.74, "text": "quand", "space_after": True},
    {"time": 45.05, "text": "tu", "space_after": True},
    {"time": 45.33, "text": "dé", "space_after": False},
    {"time": 45.64, "text": "am", "space_after": False},
    {"time": 45.97, "text": "bules", "space_after": True},
    {"time": 47.21, "text": "te", "space_after": True},
    {"time": 47.58, "text": "dan", "space_after": False},
    {"time": 47.84, "text": "di", "space_after": False},
    {"time": 48.14, "text": "nant", "space_after": True},
    {"time": 49.23, "text": "un", "space_after": True},
    {"time": 49.54, "text": "peu", "space_after": True},
    {"time": 49.87, "text": "ri", "space_after": False},
    {"time": 50.16, "text": "di", "space_after": False},
    {"time": 50.45, "text": "cule", "space_after": True},
    {"time": 51.86, "text": "Char", "space_after": False},
    {"time": 52.14, "text": "lie", "space_after": True},
    {"time": 52.44, "text": "Cha", "space_after": False},
    {"time": 52.74, "text": "plin", "space_after": True},
    {"time": 53.54, "text": "de", "space_after": False},
    {"time": 53.83, "text": "vant", "space_after": True},
    {"time": 54.11, "text": "la", "space_after": True},
    {"time": 54.41, "text": "ca", "space_after": False},
    {"time": 54.69, "text": "mé", "space_after": False},
    {"time": 54.99, "text": "ra", "space_after": True},
    {"time": 56.31, "text": "sa", "space_after": False},
    {"time": 56.62, "text": "crée", "space_after": True},
    {"time": 56.92, "text": "bo", "space_after": False},
    {"time": 57.22, "text": "bine", "space_after": True},
    {"time": 58.02, "text": "sans", "space_after": True},
    {"time": 58.33, "text": "pa", "space_after": False},
    {"time": 58.65, "text": "roles", "space_after": True},
    {"time": 58.94, "text": "au", "space_after": True},
    {"time": 59.23, "text": "ci", "space_after": False},
    {"time": 59.5, "text": "né", "space_after": False},
    {"time": 59.64, "text": "ma", "space_after": True},
    {"time": 60.85, "text": "Char", "space_after": False},
    {"time": 61.15, "text": "lie", "space_after": True},
    {"time": 61.46, "text": "Cha", "space_after": False},
    {"time": 61.77, "text": "plin", "space_after": True},
    {"time": 62.56, "text": "tout", "space_after": True},
    {"time": 62.89, "text": "l'monde", "space_after": True},
    {"time": 63.19, "text": "t'ap", "space_after": False},
    {"time": 63.46, "text": "pelle", "space_after": True},
    {"time": 63.75, "text": "Char", "space_after": False},
    {"time": 64.03, "text": "lot", "space_after": True},
    {"time": 65.17, "text": "dans", "space_after": True},
    {"time": 65.44, "text": "tes", "space_after": True},
    {"time": 65.73, "text": "films", "space_after": True},
    {"time": 66.05, "text": "tu", "space_after": True},
    {"time": 66.32, "text": "nous", "space_after": True},
    {"time": 66.59, "text": "fais", "space_after": True},
    {"time": 66.88, "text": "l'grand", "space_after": True},
    {"time": 67.16, "text": "nu", "space_after": False},
    {"time": 67.44, "text": "mé", "space_after": False},
    {"time": 67.68, "text": "ro", "space_after": True}
]

# Predicting Verse 2 based on Verse 1 rhythm
# Verse 1 started at 20.29. Chorus 1 ended around 67.68.
# Interval between lines is roughly similar.
# Verse 2: Malicieux et maladroit... starts after a short pause.
v2_start = 72.0 # Placeholder estimation
lyrics_data_v2 = [
    {"time": v2_start + 0.0, "text": "Ma", "space_after": False}, {"time": v2_start + 0.3, "text": "li", "space_after": False}, {"time": v2_start + 0.6, "text": "cieux", "space_after": True}, {"time": v2_start + 1.2, "text": "et", "space_after": True}, {"time": v2_start + 1.5, "text": "ma", "space_after": False}, {"time": v2_start + 1.8, "text": "la", "space_after": False}, {"time": v2_start + 2.1, "text": "droit", "space_after": True},
    {"time": v2_start + 3.0, "text": "Jus", "space_after": False}, {"time": v2_start + 3.3, "text": "ti", "space_after": False}, {"time": v2_start + 3.6, "text": "cier", "space_after": True}, {"time": v2_start + 4.2, "text": "et", "space_after": True}, {"time": v2_start + 4.5, "text": "hors-la-", "space_after": False}, {"time": v2_start + 4.8, "text": "loi", "space_after": True},
    {"time": v2_start + 5.7, "text": "Même", "space_after": True}, {"time": v2_start + 6.0, "text": "ba", "space_after": False}, {"time": v2_start + 6.3, "text": "gar", "space_after": False}, {"time": v2_start + 6.6, "text": "reur", "space_after": True}, {"time": v2_start + 7.2, "text": "quel", "space_after": False}, {"time": v2_start + 7.5, "text": "que", "space_after": False}, {"time": v2_start + 7.8, "text": "fois", "space_after": True},
    {"time": v2_start + 9.0, "text": "Mé", "space_after": False}, {"time": v2_start + 9.3, "text": "lan", "space_after": False}, {"time": v2_start + 9.6, "text": "co", "space_after": False}, {"time": v2_start + 9.9, "text": "lique", "space_after": True},
    {"time": v2_start + 11.0, "text": "Tell'", "space_after": False}, {"time": v2_start + 11.3, "text": "ment", "space_after": True}, {"time": v2_start + 11.6, "text": "é", "space_after": False}, {"time": v2_start + 11.9, "text": "mou", "space_after": False}, {"time": v2_start + 12.2, "text": "vant", "space_after": True},
    {"time": v2_start + 13.5, "text": "« Mé", "space_after": False}, {"time": v2_start + 13.8, "text": "lan", "space_after": False}, {"time": v2_start + 14.1, "text": "co", "space_after": False}, {"time": v2_start + 14.4, "text": "mique »", "space_after": True},
    {"time": v2_start + 15.5, "text": "Bur", "space_after": False}, {"time": v2_start + 15.8, "text": "lesque,", "space_after": True}, {"time": v2_start + 16.1, "text": "boul'", "space_after": False}, {"time": v2_start + 16.4, "text": "ver", "space_after": False}, {"time": v2_start + 16.7, "text": "sant", "space_after": True},
    # Subseq lines will follow the pattern. Let's just group them into lines for the HTML builder.
]

# Grouping Verse 1 + Chorus 1 (from user input)
v1_lines = []
temp_line = []
for i, item in enumerate(lyrics_data_part1):
    temp_line.append(item)
    if i < len(lyrics_data_part1) - 1:
        # Detected line break in user input by time gap
        if lyrics_data_part1[i+1]['time'] - item['time'] > 1.2:
            v1_lines.append(temp_line)
            temp_line = []
    else:
        v1_lines.append(temp_line)

# Placeholder for Verse 2 + Chorus 2 (User will sync them later if needed)
# For now, let's just add the text without precise timing to avoid cluttering if not synced yet, 
# or use predicted ones.

html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Karaoké - Charlie Chaplin</title>
    <style>
        :root {
            --bg-color: #0f172a;
            --text-color: #f8fafc;
            --highlight-color: #facc15; 
            --muted-color: #64748b;
        }

        body {
            margin: 0;
            padding: 0;
            background: radial-gradient(circle at center, #1e293b 0%, var(--bg-color) 100%);
            color: var(--text-color);
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            height: 100vh;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .container {
            flex-grow: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            position: relative;
            z-index: 10;
        }

        .lyrics-window {
            height: 60vh;
            width: 80%;
            max-width: 800px;
            position: relative;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }

        .lyrics-track {
            position: absolute;
            top: 50%;
            transform: translateY(0%);
            transition: transform 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            width: 100%;
            text-align: center;
        }

        .line {
            font-size: 2.5rem;
            font-weight: 700;
            padding: 15px 10px;
            margin: 10px 0;
            color: var(--muted-color);
            opacity: 0.3;
            transform: scale(0.9);
            transition: all 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            text-shadow: 0 4px 6px rgba(0,0,0,0.5);
            line-height: 1.5;
            white-space: pre-wrap;
        }

        .line.active {
            opacity: 1;
            transform: scale(1.1);
        }

        .line.past {
            opacity: 0;
            transform: scale(0.8) translateY(-20px);
        }

        .syllable {
            display: inline-block;
            transition: color 0.1s;
        }

        .syllable.active {
            color: var(--highlight-color);
            text-shadow: 0 0 20px rgba(250, 204, 21, 0.8);
        }

        .controls {
            padding: 20px;
            background: rgba(15, 23, 42, 0.8);
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 20px;
            backdrop-filter: blur(10px);
            z-index: 20;
        }
        
        button {
            background-color: var(--highlight-color);
            color: #000;
            border: none;
            padding: 12px 24px;
            font-size: 1rem;
            font-weight: bold;
            border-radius: 50px;
            cursor: pointer;
            transition: transform 0.2s, background-color 0.2s;
        }

        button:hover {
            transform: translateY(-2px);
            background-color: #eab308;
        }
        
        .btn-sync {
            background-color: transparent;
            color: #fff;
            border: 1px solid #fff;
            font-size: 0.8rem;
            padding: 8px 16px;
        }

        audio {
            width: 300px;
        }

        #ball {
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
        }
        
        #ball.visible {
            opacity: 1;
            transition: opacity 0.3s;
        }
        
        /* Countdown Overlay */
        #countdown {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 15rem;
            font-weight: 900;
            color: var(--highlight-color);
            z-index: 1000;
            pointer-events: none;
            opacity: 0;
            text-shadow: 0 0 50px rgba(250, 204, 21, 0.5);
            transition: opacity 0.2s;
        }
        
        #countdown.visible {
            opacity: 1;
            animation: pulse 1s ease-out infinite;
        }
        
        @keyframes pulse {
            0% { transform: translate(-50%, -50%) scale(1); }
            50% { transform: translate(-50%, -50%) scale(1.2); }
            100% { transform: translate(-50%, -50%) scale(1); }
        }

        .sync-panel {
            display: none;
            position: absolute;
            top: 20px;
            right: 20px;
            background: rgba(0,0,0,0.9);
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #444;
            z-index: 2000;
            max-width: 350px;
        }

        .sync-panel.active {
            display: block;
        }

        .sync-panel textarea {
            width: 100%;
            height: 150px;
            background: #111;
            color: #0f0;
            font-family: monospace;
            border: 1px solid #444;
            margin-top: 10px;
            font-size: 0.8rem;
        }
        
    </style>
</head>
<body>

    <div id="countdown"></div>
    <div id="ball"></div>

    <div class="container">
        <div class="lyrics-window">
            <div class="lyrics-track" id="lyricsTrack">
                <!-- Lyrics injected here -->
            </div>
        </div>
    </div>

        <audio id="audioPlayer" controls src="Memu-S1-C-7-8HC-Charlie-Chaplin_0.mp3"></audio>
        <button id="toggleBallBtn">🔴 Balle: ON</button>
        <button id="toggleSyncBtn" class="btn-sync">Mode Synchro</button>
    </div>

    <script>
        let lyricsData = """ + json.dumps(v1_lines) + """;
        
        const audio = document.getElementById('audioPlayer');
        const track = document.getElementById('lyricsTrack');
        const ball = document.getElementById('ball');
        const countdownEl = document.getElementById('countdown');
        
        let currentLineIndex = -1;
        let lineElements = [];
        let allSyllablesFlat = [];
        
        let isSyncing = false;
        let syncIndex = 0;

        function initLyrics() {
            track.innerHTML = '';
            lineElements = [];
            allSyllablesFlat = [];
            
            lyricsData.forEach((lineArray, lIdx) => {
                const div = document.createElement('div');
                div.className = 'line';
                div.id = 'line-' + lIdx;
                
                lineArray.forEach((syl, sIdx) => {
                    const span = document.createElement('span');
                    span.className = 'syllable';
                    span.id = `syl-${lIdx}-${sIdx}`;
                    span.innerHTML = syl.text + (syl.space_after ? "&nbsp;" : "");
                    div.appendChild(span);
                    
                    allSyllablesFlat.push({
                        time: syl.time,
                        lineIndex: lIdx,
                        sylIndex: sIdx,
                        element: span,
                        dataRef: syl
                    });
                });
                
                track.appendChild(div);
                lineElements.push(div);
            });
            updateLinePosition(0);
            setTimeout(cacheSyllablePositions, 100);
        }

        function cacheSyllablePositions() {
            allSyllablesFlat.forEach(item => {
                const rect = item.element.getBoundingClientRect();
                item.cachedX = rect.left + (rect.width / 2);
                item.cachedY = rect.top - 20;
            });
        }

        window.addEventListener('resize', cacheSyllablePositions);

        function updateLinePosition(index) {
            if (index < 0 || index >= lineElements.length) return;
            
            const activeLine = lineElements[index];
            const offset = activeLine.offsetTop;
            track.style.transform = `translateY(-${offset}px)`;

            lineElements.forEach((el, i) => {
                if (i < index) {
                    el.className = 'line past';
                } else if (i === index) {
                    el.className = 'line active';
                } else {
                    el.className = 'line';
                }
            });
            // Re-cache positions after scroll/layout shift
            setTimeout(cacheSyllablePositions, 300);
        }

        let animationFrameId = null;
        function startAnimationLoop() {
            function update() {
                const currentTime = audio.currentTime;
                
                // 1. Countdown logic
                if (currentTime >= 17 && currentTime < 18) {
                    countdownEl.innerText = "3";
                    countdownEl.classList.add('visible');
                } else if (currentTime >= 18 && currentTime < 19) {
                    countdownEl.innerText = "2";
                } else if (currentTime >= 19 && currentTime < 20.2) {
                    countdownEl.innerText = "1";
                } else {
                    countdownEl.classList.remove('visible');
                }

                if (!isSyncing) {
                    let activeSyl = null;
                    let targetLineIdx = currentLineIndex;
                    
                    for (let i = allSyllablesFlat.length - 1; i >= 0; i--) {
                        if (currentTime >= allSyllablesFlat[i].time) {
                            activeSyl = allSyllablesFlat[i];
                            targetLineIdx = activeSyl.lineIndex;
                            break;
                        }
                    }
                    
                    if (activeSyl) {
                        if (targetLineIdx !== currentLineIndex) {
                            currentLineIndex = targetLineIdx;
                            updateLinePosition(currentLineIndex);
                        }
                        
                        // Highlights
                        lyricsData[currentLineIndex].forEach((_, sIdx) => {
                            const span = document.getElementById(`syl-${currentLineIndex}-${sIdx}`);
                            if (sIdx <= activeSyl.sylIndex) span.classList.add('active');
                            else span.classList.remove('active');
                        });
                        
                        if (window.ballEnabled !== false) {
                            ball.classList.add('visible');
                            ball.style.transform = `translate3d(${activeSyl.cachedX}px, ${activeSyl.cachedY}px, 0)`;
                        } else {
                            ball.classList.remove('visible');
                        }
                    } else {
                        ball.classList.remove('visible');
                    }
                }

                animationFrameId = requestAnimationFrame(update);
            }
            animationFrameId = requestAnimationFrame(update);
        }

        audio.addEventListener('play', () => {
            if (!animationFrameId) startAnimationLoop();
        });

        window.addEventListener('resize', () => {
            if (currentLineIndex >= 0) updateLinePosition(currentLineIndex);
        });

        // Toggle Ball Visibility
        const toggleBallBtn = document.getElementById('toggleBallBtn');
        window.ballEnabled = true;
        toggleBallBtn.onclick = () => {
            window.ballEnabled = !window.ballEnabled;
            toggleBallBtn.innerHTML = window.ballEnabled ? "🔴 Balle: ON" : "⚪ Balle: OFF";
            if (!window.ballEnabled) ball.classList.remove('visible');
        };

        // Toggle Sync Panel
        const toggleSyncBtn = document.getElementById('toggleSyncBtn');
        toggleSyncBtn.addEventListener('click', () => {
            // Reusing old logic to show panel if needed
            alert("Mode Synchro possible. Pour le moment j'ai injecté vos temps de 20s !");
        });

        initLyrics();
    </script>
</body>
</html>
"""

with open('karaoke.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Karaoke updated with manual sync data and countdown!")
