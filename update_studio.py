import re

with open('build_studio.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update renderEditor()
render_editor_old = """    function renderEditor() {
        editorContent.innerHTML = '';
        state.lyricsData.forEach((line, lIdx) => {
            const lineDiv = document.createElement('div');
            lineDiv.className = 'editing-line';
            
            line.forEach((syl, sIdx) => {
                const span = document.createElement('span');
                span.className = 'edit-syllable';
                span.contentEditable = true;
                span.innerText = syl.text;
                span.addEventListener('blur', () => { 
                    state.lyricsData[lIdx][sIdx].text = span.innerText; 
                });
                
                lineDiv.appendChild(span);
                if (syl.space_after) {
                    const spacer = document.createElement('span');
                    spacer.className = 'syl-break';
                    spacer.innerText = '_';
                    lineDiv.appendChild(spacer);
                }
            });
            editorContent.appendChild(lineDiv);
        });
    }"""

render_editor_new = """    function buildLineString(line) {
        let str = "";
        line.forEach((s, idx) => {
            str += s.text;
            if (s.space_after) str += " ";
            else if (idx < line.length - 1) str += "-";
        });
        return str;
    }

    function parseLineString(str) {
        const words = str.trim().split(/\\s+/);
        let line = [];
        words.forEach((w) => {
            const syls = w.split('-');
            syls.forEach((s, sIdx) => {
                if (s.trim().length > 0) {
                    line.push({
                        text: s.trim(),
                        space_after: sIdx === syls.length - 1,
                        time: 0
                    });
                }
            });
        });
        return line;
    }

    function renderEditor() {
        editorContent.innerHTML = `<div style="background: rgba(255,255,255,0.05); padding: 15px; border-radius: 8px; margin-bottom: 20px; font-size: 0.9rem;">
            <b>Mode d'emploi (Astuce) :</b><br>
            • Utilisez des <b>espaces</b> pour séparer les mots.<br>
            • Utilisez des <b>tirets (-)</b> pour séparer les syllabes d'un mot (ex: <i>va-ga-bond</i>).<br>
            Corrigez le texte ci-dessous si le découpage automatique s'est trompé.
        </div>`;
        state.lyricsData.forEach((line, lIdx) => {
            const lineDiv = document.createElement('div');
            lineDiv.className = 'editing-line';
            lineDiv.style.padding = '5px';
            lineDiv.style.border = 'none';
            
            const input = document.createElement('input');
            input.type = 'text';
            input.style = "width: 100%; padding: 12px; background: #0f172a; color: #fff; border: 1px solid #334155; border-radius: 6px; font-size: 1.1rem; font-family: monospace;";
            input.value = buildLineString(line);
            
            input.addEventListener('change', () => {
                state.lyricsData[lIdx] = parseLineString(input.value);
            });
            
            lineDiv.appendChild(input);
            editorContent.appendChild(lineDiv);
        });
    }"""

content = content.replace(render_editor_old, render_editor_new)

# 2. Fix Preview Logic
preview_logic_old = """        if (state.currentStep !== 'preview') return;
        let active = null;
        let activeLine = -1;
        
        state.lyricsData.forEach((line, lIdx) => {
            line.forEach((syl, sIdx) => {
                if (now >= syl.time) {
                    active = { lIdx, sIdx, syl };
                    activeLine = lIdx;
                }
            });
        });"""

preview_logic_new = """        if (state.currentStep !== 'preview') return;
        let active = null;
        let activeLine = -1;
        
        state.lyricsData.forEach((line, lIdx) => {
            line.forEach((syl, sIdx) => {
                if (syl.time > 0 && now >= syl.time) {
                    active = { lIdx, sIdx, syl };
                    activeLine = lIdx;
                }
            });
        });"""

content = content.replace(preview_logic_old, preview_logic_new)

# 3. Add Sync Controls & Undo
prepare_sync_old = """    // --- SYNC MODE ---
    function prepareSync() {
        const container = document.getElementById('syncContent');
        container.innerHTML = `<h3>${t('sync_title')}</h3><p>${t('sync_desc')}</p>`;"""

prepare_sync_new = """    // --- SYNC MODE ---
    function prepareSync() {
        const container = document.getElementById('syncContent');
        container.innerHTML = `<h3>${t('sync_title')}</h3>
        <p>${t('sync_desc')} Ou annulez avec RETOUR ARRIÈRE.</p>
        <div style="display: flex; gap: 10px; justify-content: center; margin-bottom: 20px;">
            <button id="btnUndo" class="secondary">⬅️ Annuler (Retour Arr.)</button>
            <button id="btnSpeed" class="secondary">Vitesse: 1.0x</button>
            <button id="btnResetSync" style="background: var(--danger);">Recommencer</button>
        </div>`;"""

content = content.replace(prepare_sync_old, prepare_sync_new)

# Add event listeners for new sync buttons
sync_events_old = """    function updateSyncHighlight() {"""
sync_events_new = """    document.addEventListener('click', (e) => {
        if (e.target.id === 'btnUndo') {
            undoSync();
        } else if (e.target.id === 'btnSpeed') {
            const speeds = [1.0, 0.75, 0.5];
            let current = parseFloat(mainAudio.playbackRate);
            let nextIndex = (speeds.indexOf(current) + 1) % speeds.length;
            mainAudio.playbackRate = speeds[nextIndex];
            e.target.innerText = `Vitesse: ${speeds[nextIndex]}x`;
        } else if (e.target.id === 'btnResetSync') {
            if (confirm("Voulez-vous vraiment effacer toute la synchronisation ?")) {
                state.flatSyllables.forEach(s => s.data.time = 0);
                state.syncIndex = 0;
                mainAudio.currentTime = 0;
                mainAudio.pause();
                updateSyncHighlight();
            }
        }
    });

    function undoSync() {
        if (state.syncIndex > 0) {
            state.syncIndex--;
            const item = state.flatSyllables[state.syncIndex];
            item.data.time = 0;
            item.el.classList.remove('active');
            item.el.classList.remove('synced');
            item.el.style.color = '';
            item.el.style.textShadow = '';
            // rewind audio slightly
            if (state.syncIndex > 0) {
                mainAudio.currentTime = state.flatSyllables[state.syncIndex - 1].data.time;
            } else {
                mainAudio.currentTime = 0;
            }
            updateSyncHighlight();
        }
    }

    function updateSyncHighlight() {"""

content = content.replace(sync_events_old, sync_events_new)

# Update Keydown for undo
keydown_old = """    window.addEventListener('keydown', (e) => {
        if (e.code === 'Space' && state.currentStep === 'sync') {
            e.preventDefault();
            if (state.syncIndex < state.flatSyllables.length) {"""

keydown_new = """    window.addEventListener('keydown', (e) => {
        if (state.currentStep === 'sync') {
            if (e.code === 'Backspace') {
                e.preventDefault();
                undoSync();
            } else if (e.code === 'Space') {
                e.preventDefault();
                if (state.syncIndex < state.flatSyllables.length) {"""

content = content.replace(keydown_old, keydown_new)

# Color the synced syllables for feedback
synced_color_old = """                item.el.classList.add('synced'); // optional style
                
                state.syncIndex++;"""
synced_color_new = """                item.el.classList.add('synced');
                item.el.style.color = 'var(--success)';
                item.el.style.textShadow = '0 0 10px var(--success)';
                
                state.syncIndex++;"""

content = content.replace(synced_color_old, synced_color_new)

# Ensure audio pauses and speed resets when switching steps to avoid confusion
switch_step_old = """    function switchStep(step) {
        state.currentStep = step;"""
switch_step_new = """    function switchStep(step) {
        mainAudio.pause();
        mainAudio.playbackRate = 1.0;
        state.currentStep = step;"""

content = content.replace(switch_step_old, switch_step_new)


with open('build_studio.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Studio updated via script!")
