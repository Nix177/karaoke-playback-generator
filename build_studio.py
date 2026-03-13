html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Générateur de Karaoké - Mode Studio</title>
    <style>
        :root {
            --bg-color: #0f172a;
            --panel-bg: #1e293b;
            --accent-color: #facc15;
            --text-main: #f8fafc;
            --text-dim: #94a3b8;
            --danger: #ef4444;
            --success: #22c55e;
        }

        body {
            margin: 0;
            padding: 0;
            background-color: var(--bg-color);
            color: var(--text-main);
            font-family: 'Inter', system-ui, sans-serif;
            display: flex;
            flex-direction: column;
            height: 100vh;
            overflow: hidden;
        }

        header {
            padding: 1rem 2rem;
            background: rgba(15, 23, 42, 0.9);
            border-bottom: 1px solid rgba(255,255,255,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
            backdrop-filter: blur(10px);
        }

        .studio-container {
            display: grid;
            grid-template-columns: 350px 1fr;
            flex-grow: 1;
            overflow: hidden;
        }

        /* sidebar - Setup space */
        .sidebar {
            background-color: var(--panel-bg);
            padding: 20px;
            border-right: 1px solid rgba(255,255,255,0.05);
            display: flex;
            flex-direction: column;
            gap: 20px;
            overflow-y: auto;
        }

        .sidebar h2 { font-size: 1.2rem; margin-top: 0; display: flex; align-items: center; gap: 8px; }

        .form-group { display: flex; flex-direction: column; gap: 8px; }
        label { font-size: 0.9rem; color: var(--text-dim); }
        textarea { 
            background: #0f172a; border: 1px solid #334155; color: white; padding: 10px; 
            border-radius: 6px; resize: vertical; min-height: 150px; font-family: inherit;
        }
        input[type="file"] { font-size: 0.8rem; }

        /* Main Workspace */
        .workspace {
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
            overflow-y: auto;
            position: relative;
        }

        .steps-nav { display: flex; gap: 10px; margin-bottom: 10px; }
        .step-pill { 
            padding: 6px 16px; border-radius: 20px; background: #334155; font-size: 0.85rem; 
            cursor: pointer; transition: 0.2s; color: var(--text-dim);
        }
        .step-pill.active { background: var(--accent-color); color: #000; font-weight: bold; }

        .canvas-area {
            flex-grow: 1;
            background: rgba(0,0,0,0.2);
            border-radius: 12px;
            padding: 40px;
            position: relative;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        /* Editor Styles */
        .editing-line {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 20px;
            padding: 15px;
            border: 1px dashed rgba(255,255,255,0.1);
            border-radius: 8px;
            width: 100%;
        }

        .edit-syllable {
            background: #334155;
            padding: 4px 8px;
            border-radius: 4px;
            cursor: text;
            min-width: 20px;
            border: 1px solid transparent;
        }
        .edit-syllable:focus { outline: none; border-color: var(--accent-color); background: #475569; }
        .syl-break { color: var(--accent-color); font-weight: bold; margin: 0 2px; opacity: 0.5; }

        /* Calibration Styles */
        .calibration-view {
            width: 100%;
            text-align: center;
        }
        .calibration-view:fullscreen { background: #0f172a; padding: 50px; overflow-y: auto; }
        .cal-line { font-size: 2rem; margin: 20px 0; opacity: 0.3; transition: 0.3s; }
        .cal-line.active { opacity: 1; color: var(--accent-color); transform: scale(1.1); }
        .cal-syl.active { color: var(--accent-color); text-shadow: 0 0 10px var(--accent-color); }

        /* Controls */
        .bottom-bar {
            background: #0f172a;
            padding: 15px 30px;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 20px;
            border-top: 1px solid rgba(255,255,255,0.1);
        }

        button {
            background: var(--accent-color);
            color: black;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.1s;
        }
        button:hover { filter: brightness(1.1); }
        button:active { transform: scale(0.95); }
        button.secondary { background: #334155; color: white; }

        #ball {
            position: absolute;
            width: 16px;
            height: 16px;
            background: var(--danger);
            border-radius: 50%;
            pointer-events: none;
            display: none;
            z-index: 100;
            will-change: transform;
            transform: translate3d(-100px, -100px, 0);
        }

        /* Countdown */
        #countdown-ui {
            position: absolute; font-size: 10rem; font-weight: 900; color: var(--accent-color);
            top: 50%; left: 50%; transform: translate(-50%, -50%); display: none;
        }

        /* Hidden helpers */
        .hidden { display: none !important; }
        
        .export-box {
            position: absolute; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(15,23,42,0.95); display: none; flex-direction: column;
            align-items: center; justify-content: center; z-index: 3000;
        }
        .export-box textarea { width: 80%; height: 60%; }
        
    </style>
</head>
<body>

<header>
    <div style="font-weight: bold; font-size: 1.2rem;">KARAOKE GENERATOR <span style="font-weight: normal; opacity: 0.5;">STUDIO</span></div>
    <div style="display: flex; gap: 15px; align-items: center;">
        <select id="uiLangSelect" style="background:transparent; color:white; border:1px solid rgba(255,255,255,0.3); padding:5px; border-radius:4px; font-size:0.8rem;">
            <option value="fr" style="background:#0f172a; color:white;">🇫🇷 Français</option>
            <option value="en" style="background:#0f172a; color:white;">🇬🇧 English</option>
            <option value="es" style="background:#0f172a; color:white;">🇪🇸 Español</option>
            <option value="de" style="background:#0f172a; color:white;">🇩🇪 Deutsch</option>
            <option value="it" style="background:#0f172a; color:white;">🇮🇹 Italiano</option>
        </select>
        <input type="file" id="importHtmlInput" accept=".html" style="display:none;">
        <button id="importHtmlBtn" class="secondary" data-i18n="btn_import_html">Importer Projet (HTML)</button>
        <button id="exportBtn" class="secondary" data-i18n="btn_export">Exporter le Projet</button>
    </div>
</header>

<div class="studio-container">
    <div class="sidebar">
        <h2 data-i18n="title_config">⚙️ Configuration</h2>
        
        <div class="form-group">
            <label data-i18n="label_audio">Musique (MP3/WAV)</label>
            <input type="file" id="audioUpload" accept="audio/*">
        </div>

        <div class="form-group">
            <label data-i18n="label_lyrics">Paroles (Texte brut)</label>
            <textarea id="lyricsInput" data-i18n-ph="ph_lyrics" placeholder="Collez vos paroles ici..."></textarea>
        </div>

        <div class="form-group">
            <label data-i18n="label_save_load">Sauvegarder / Charger un projet (.json)</label>
            <div style="display: flex; gap: 10px;">
                <button id="saveProjectBtn" class="secondary" style="font-size: 0.7rem; padding: 5px; flex-grow: 1;" data-i18n="btn_save">Sauvegarder JSON</button>
                <input type="file" id="loadProjectInput" accept=".json" style="display:none;">
                <button id="loadProjectBtn" class="secondary" style="font-size: 0.7rem; padding: 5px; flex-grow: 1;" data-i18n="btn_load">Charger JSON</button>
            </div>
        </div>
        
        <div class="form-group">
            <label data-i18n="label_lang_split">Langue (Découpage syllabique)</label>
            <select id="langSelect" style="background:#0f172a; color:white; border:1px solid #334155; padding:8px; border-radius:4px;">
                <option value="fr">Français (French)</option>
                <option value="en">English (Anglais)</option>
                <option value="es">Español (Espagnol)</option>
                <option value="it">Italiano (Italien)</option>
                <option value="de">Deutsch (Allemand)</option>
                <option value="ar">العربية (Arabe)</option>
                <option value="other">Autre / Basic Split</option>
            </select>
        </div>

        <button id="applySetupBtn" data-i18n="btn_generate">Générer les Syllabes</button>
        
        <hr style="width: 100%; border: 0; border-top: 1px solid #334155;">
        
        <div class="form-group">
            <label data-i18n="label_offset">Décalage Intro (secondes)</label>
            <input type="number" id="introOffset" value="0" step="0.5" style="background:#0f172a; color:white; border:1px solid #334155; padding:5px; border-radius:4px;">
        </div>
        
        <div style="margin-top: auto; font-size: 0.8rem; color: var(--text-dim);" data-i18n="hint_click">
            Astuce: Cliquez sur une syllabe dans l'espace de travail pour la modifier.
        </div>
    </div>

    <div class="workspace">
        <div class="steps-nav">
            <div class="step-pill active" data-step="edit" data-i18n="tab_edit">1. Édition des Syllabes</div>
            <div class="step-pill" data-step="sync" data-i18n="tab_sync">2. Synchronisation (Espace)</div>
            <div class="step-pill" data-step="preview" data-i18n="tab_preview">3. Aperçu Final</div>
        </div>

        <div class="canvas-area">
            <div id="ball"></div>
            <div id="countdown-ui"></div>
            
            <!-- View: Editor -->
            <div id="editView" class="view-panel" style="width: 100%;">
                <p style="color: var(--text-dim); text-align: center;" data-i18n="msg_empty">Les syllabes apparaîtront ici après avoir cliqué sur "Générer".</p>
                <div id="editorContent"></div>
            </div>

            <!-- View: Sync -->
            <div id="syncView" class="view-panel hidden calibration-view">
                <div id="syncContent"></div>
            </div>

            <!-- View: Preview -->
            <div id="previewView" class="view-panel hidden calibration-view">
                <div id="previewContent"></div>
            </div>
        </div>
    </div>
</div>

<div class="bottom-bar">
    <audio id="mainAudio" controls></audio>
</div>

<div id="exportOverlay" class="export-box">
    <h3 data-i18n="export_title">Projet Prêt !</h3>
    <p data-i18n="export_desc">Copiez ce code dans un fichier .html pour l'utiliser partout.</p>
    
    <div style="margin-bottom: 15px; width: 80%; text-align: left;">
        <label data-i18n="label_project_name" style="margin-bottom: 5px; display: block;">Nom du Projet :</label>
        <input type="text" id="projectNameInput" style="width: 100%; padding: 10px; background: #0f172a; color: white; border: 1px solid #334155; border-radius: 6px;">
    </div>

    <p id="exportAudioWarning" style="color: var(--accent-color); font-size: 0.9rem; margin-top: -10px;"></p>
    <textarea id="exportArea" readonly></textarea>
    <div style="margin-top: 20px; display: flex; gap: 10px;">
        <button id="closeExportBtn" class="secondary" data-i18n="btn_close">Fermer</button>
        <button id="downloadBtn" data-i18n="btn_download">Télécharger le fichier HTML</button>
    </div>
</div>

<script>
    const setupBtn = document.getElementById('applySetupBtn');
    const audioUpload = document.getElementById('audioUpload');
    const mainAudio = document.getElementById('mainAudio');
    const lyricsInput = document.getElementById('lyricsInput');
    const editorContent = document.getElementById('editorContent');
    const countdownEl = document.getElementById('countdown-ui');
    const ball = document.getElementById('ball');
    const workspace = document.querySelector('.workspace');
    
    let state = {
        audioUrl: null,
        audioFileName: '',
        lyricsData: [], 
        currentStep: 'edit',
        syncIndex: 0,
        flatSyllables: [],
        introOffset: 0,
        i18nData: {
            "fr": {
                "btn_export": "Exporter le Projet", "title_config": "⚙️ Configuration", "label_audio": "Musique (MP3/WAV)",
                "label_lyrics": "Paroles (Texte brut)", "ph_lyrics": "Collez vos paroles ici...", "label_save_load": "Sauvegarder / Charger un projet (.json)",
                "btn_save": "Sauvegarder JSON", "btn_load": "Charger JSON", "label_lang_split": "Langue (Découpage syllabique)",
                "btn_generate": "Générer les Syllabes", "label_offset": "Décalage Intro (secondes)",
                "hint_click": "Astuce: Cliquez sur une syllabe dans l'espace de travail pour la modifier.",
                "tab_edit": "1. Édition des Syllabes", "tab_sync": "2. Synchronisation (Espace)", "tab_preview": "3. Aperçu Final",
                "msg_empty": "Les syllabes apparaîtront ici après avoir cliqué sur 'Générer'.", "export_title": "Projet Prêt !",
                "export_desc": "Copiez ce code dans un fichier .html pour l'utiliser partout.", 
                "btn_close": "Fermer", "btn_download": "Télécharger le fichier HTML",
                "alert_lyrics": "Entrez des paroles d'abord !", "alert_import_ok": "Projet importé avec succès !",
                "alert_import_err": "Erreur d'import : assurez-vous que le JSON est valide.", "alert_save_empty": "Rien à sauvegarder !",
                "alert_sync_done" : "Synchronisation terminée ! Passez à l'aperçu.", "sync_title": "Prêt pour la synchronisation",
                "sync_desc": "Appuyez sur 'Play' puis sur ESPACE pour chaque syllabe.",
                "msg_audio_warn": "Note : Assurez-vous que le fichier audio '[FILE]' est dans le même dossier !",
                "label_project_name": "Nom du Projet (Fichier) :",
                "btn_import_html": "Importer Projet (HTML)"
            },
            "en": {
                "btn_export": "Export Project", "title_config": "⚙️ Configuration", "label_audio": "Music (MP3/WAV)",
                "label_lyrics": "Lyrics (Plain Text)", "ph_lyrics": "Paste your lyrics here...", "label_save_load": "Save / Load Project (.json)",
                "btn_save": "Save JSON", "btn_load": "Load JSON", "label_lang_split": "Language (Syllable Split)",
                "btn_generate": "Generate Syllables", "label_offset": "Intro Offset (seconds)",
                "hint_click": "Tip: Click on a syllable in the workspace to edit it.",
                "tab_edit": "1. Edit Syllables", "tab_sync": "2. Sync (Spacebar)", "tab_preview": "3. Final Preview",
                "msg_empty": "Syllables will appear here after clicking 'Generate'.", "export_title": "Project Ready!",
                "export_desc": "Copy this code to an .html file to use it anywhere.", 
                "btn_close": "Close", "btn_download": "Download HTML File",
                "alert_lyrics": "Please enter lyrics first!", "alert_import_ok": "Project imported successfully!",
                "alert_import_err": "Import error: ensure JSON is valid.", "alert_save_empty": "Nothing to save!",
                "alert_sync_done" : "Sync complete! Proceed to Preview.", "sync_title": "Ready for Sync",
                "sync_desc": "Press 'Play' then tap SPACE for each syllable.",
                "msg_audio_warn": "Note: Make sure the audio file '[FILE]' is in the same folder !",
                "label_project_name": "Project Name (Filename):",
                "btn_import_html": "Import Project (HTML)"
            },
            "es": {
                "btn_export": "Exportar Proyecto", "title_config": "⚙️ Configuración", "label_audio": "Música (MP3/WAV)",
                "label_lyrics": "Letra (Texto)", "ph_lyrics": "Pega tu letra aquí...", "label_save_load": "Guardar / Cargar Proyecto (.json)",
                "btn_save": "Guardar JSON", "btn_load": "Cargar JSON", "label_lang_split": "Idioma (Separación de Sílabas)",
                "btn_generate": "Generar Sílabas", "label_offset": "Desplazamiento Inicio (segundos)",
                "hint_click": "Consejo: Haz clic en una sílaba para editarla.",
                "tab_edit": "1. Editar Sílabas", "tab_sync": "2. Sincronizar (Espacio)", "tab_preview": "3. Vista Previa",
                "msg_empty": "Las sílabas aparecerán aquí.", "export_title": "¡Proyecto Listo!",
                "export_desc": "Copia este código o descarga el archivo HTML.", 
                "btn_close": "Cerrar", "btn_download": "Descargar Archivo HTML",
                "alert_lyrics": "¡Ingresa letras primero!", "alert_import_ok": "¡Proyecto importado!",
                "alert_import_err": "Error al importar JSON.", "alert_save_empty": "¡Nada que guardar!",
                "alert_sync_done" : "¡Sincronización terminada!", "sync_title": "Listo para Sincronizar",
                "sync_desc": "Presiona 'Play' y luego ESPACIO por cada sílaba.",
                "msg_audio_warn": "Nota: ¡Asegúrate de tener el audio '[FILE]' en la misma carpeta!",
                "label_project_name": "Nombre del Proyecto (Archivo):",
                "btn_import_html": "Importar Proyecto (HTML)"
            },
            "de": {
                "btn_export": "Projekt Exportieren", "title_config": "⚙️ Konfiguration", "label_audio": "Musik (MP3/WAV)",
                "label_lyrics": "Songtext (Klartext)", "ph_lyrics": "Text hier einfügen...", "label_save_load": "Projekt Speichern / Laden (.json)",
                "btn_save": "JSON Speichern", "btn_load": "JSON Laden", "label_lang_split": "Sprache (Silbentrennung)",
                "btn_generate": "Silben Generieren", "label_offset": "Intro-Offset (Sekunden)",
                "hint_click": "Tipp: Klicken Sie auf eine Silbe, um sie zu bearbeiten.",
                "tab_edit": "1. Silben Bearbeiten", "tab_sync": "2. Synchro (Leertaste)", "tab_preview": "3. Vorschau",
                "msg_empty": "Silben erscheinen hier nach 'Generieren'.", "export_title": "Projekt Fertig!",
                "export_desc": "Diesen HTML Code verwenden oder herunterladen.", 
                "btn_close": "Schließen", "btn_download": "HTML-Datei Herunterladen",
                "alert_lyrics": "Bitte zuerst Text eingeben!", "alert_import_ok": "Projekt importiert!",
                "alert_import_err": "Importfehler: ungültiges JSON.", "alert_save_empty": "Nichts zu speichern!",
                "alert_sync_done" : "Synchronisation abgeschlossen!", "sync_title": "Bereit zur Synchronisation",
                "sync_desc": "Klicken Sie 'Play' dann LEERTASTE für jede Silbe.",
                "msg_audio_warn": "Hinweis: Bitte das Audio '[FILE]' im selben Ordner platzieren!",
                "label_project_name": "Projektname (Dateiname):",
                "btn_import_html": "Projekt Importieren (HTML)"
            },
            "it": {
                "btn_export": "Esporta Progetto", "title_config": "⚙️ Configurazione", "label_audio": "Musica (MP3/WAV)",
                "label_lyrics": "Testo (Testo normale)", "ph_lyrics": "Incolla il testo qui...", "label_save_load": "Salva / Carica Progetto (.json)",
                "btn_save": "Salva JSON", "btn_load": "Carica JSON", "label_lang_split": "Lingua (Divisione in Sillabe)",
                "btn_generate": "Genera Sillabe", "label_offset": "Sfalsamento Intro (secondi)",
                "hint_click": "Suggerimento: fai clic su una sillaba per modificarla.",
                "tab_edit": "1. Modifica Sillabe", "tab_sync": "2. Sincronizza (Spazio)", "tab_preview": "3. Anteprima Finale",
                "msg_empty": "Le sillabe appariranno qui.", "export_title": "Progetto Pronto!",
                "export_desc": "Copia il codice HTML o scarica il file.", 
                "btn_close": "Chiudi", "btn_download": "Scarica File HTML",
                "alert_lyrics": "Inserisci il testo prima!", "alert_import_ok": "Progetto importato!",
                "alert_import_err": "Errore JSON.", "alert_save_empty": "Niente da salvare!",
                "alert_sync_done" : "Sincronizzazione completata!", "sync_title": "Pronto per la Sincronizzazione",
                "sync_desc": "Premi 'Play' e usa SPAZIO per ogni sillaba.",
                "msg_audio_warn": "Nota: Assicurati che l'audio '[FILE]' sia nella stessa cartella!",
                "label_project_name": "Nome del Progetto (File):",
                "btn_import_html": "Importa Progetto (HTML)"
            }
        },
        langU: 'fr'
    };

    function t(key) {
        return state.i18nData[state.langU][key] || state.i18nData['fr'][key] || key;
    }

    document.getElementById('uiLangSelect').addEventListener('change', (e) => {
        state.langU = e.target.value;
        updateUI();
        saveState();
    });

    function saveState() {
        if (state.lyricsData && state.lyricsData.length > 0) {
            localStorage.setItem('karaoke_lyrics', JSON.stringify(state.lyricsData));
        }
        localStorage.setItem('karaoke_audio_name', state.audioFileName || '');
        localStorage.setItem('karaoke_lang_ui', state.langU);
        localStorage.setItem('karaoke_offset', document.getElementById('introOffset').value);
        localStorage.setItem('karaoke_raw_text', document.getElementById('lyricsInput').value);
    }

    function loadState() {
        const savedLyrics = localStorage.getItem('karaoke_lyrics');
        if (savedLyrics) {
            state.lyricsData = JSON.parse(savedLyrics);
        }
        const savedAudio = localStorage.getItem('karaoke_audio_name');
        if (savedAudio) state.audioFileName = savedAudio;
        
        const savedLang = localStorage.getItem('karaoke_lang_ui');
        if (savedLang) {
            state.langU = savedLang;
            document.getElementById('uiLangSelect').value = savedLang;
        }
        
        const savedOffset = localStorage.getItem('karaoke_offset');
        if (savedOffset) {
            document.getElementById('introOffset').value = savedOffset;
        }

        const savedRaw = localStorage.getItem('karaoke_raw_text');
        if (savedRaw) {
            document.getElementById('lyricsInput').value = savedRaw;
        }
        
        if (state.lyricsData.length > 0) {
            renderEditor();
            updateUI();
        }
    }

    // Call load on startup
    window.addEventListener('DOMContentLoaded', loadState);

    function updateUI() {
        document.querySelectorAll('[data-i18n]').forEach(el => {
            el.innerHTML = t(el.getAttribute('data-i18n'));
        });
        document.querySelectorAll('[data-i18n-ph]').forEach(el => {
            el.placeholder = t(el.getAttribute('data-i18n-ph'));
        });
        
        // Sync View dynamic titles
        const syncCont = document.getElementById('syncContent');
        if (syncCont && syncCont.querySelector('h3')) {
            syncCont.querySelector('h3').innerText = t('sync_title');
            syncCont.querySelector('p').innerText = t('sync_desc');
        }
    }

    // --- AUDIO LOAD ---
    audioUpload.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            state.audioUrl = URL.createObjectURL(file);
            state.audioFileName = file.name;
            mainAudio.src = state.audioUrl;
            saveState();
        }
    });

    mainAudio.addEventListener('play', () => {
        const btn = document.getElementById('btnPreviewPlay');
        if (btn) btn.innerHTML = '⏸️ Pause';
    });

    mainAudio.addEventListener('pause', () => {
        const btn = document.getElementById('btnPreviewPlay');
        if (btn) btn.innerHTML = "▶️ Démarrer l'Aperçu";
    });

    // --- SYLLABIFICATION ENGINE ---
    function processLyrics(rawText) {
        const lang = document.getElementById('langSelect').value;
        const lines = rawText.split('\\n');
        return lines.map(line => {
            const words = line.trim().split(/\\s+/);
            const lineSyllables = [];
            words.forEach((word, wIdx) => {
                let syls = [word]; // fallback
                
                if (lang === 'fr') {
                    // French: split on vowel groups followed by consonants
                    syls = word.match(/[^aeiouyàâéèêëîïôûù]*[aeiouyàâéèêëîïôûù]+(?:[^aeiouyàâéèêëîïôûù](?![aeiouyàâéèêëîïôûù]))*/gi) || [word];
                } else if (lang === 'en') {
                    // English: very complex, approximation by vowel sounds
                    syls = word.match(/[^aeiouy]*[aeiouy]+(?:[^aeiouy](?![aeiouy]))*/gi) || [word];
                } else if (lang === 'es' || lang === 'it') {
                    // Spanish/Italian: similar structure, strict CV alternating mostly
                    syls = word.match(/[^aeiouáéíóú]*[aeiouáéíóú]+(?:[^aeiouáéíóú](?![aeiouáéíóú]))*/gi) || [word];
                } else if (lang === 'de') {
                    // German: cluster heavy
                    syls = word.match(/[^aeiouäöü]*[aeiouäöü]+(?:[^aeiouäöü](?![aeiouäöü]))*/gi) || [word];
                } else if (lang === 'ar') {
                    // Arabic: very tricky without diacritics, simple approximation splitting characters
                    // Since arabic is often written without short vowels, a simple length based or character based split is often all we can do heuristically
                    // We will just return the word as one syllable for the user to manually split, or split every 2-3 chars
                    syls = [word];
                } else {
                    // Other / Basic: split by vowel presence
                    syls = word.match(/[^aeiou]*[aeiou]+[^aeiou]*/gi) || [word];
                }
                
                syls.forEach((s, sIdx) => {
                    lineSyllables.push({
                        text: s,
                        space_after: sIdx === syls.length - 1, // Space after last syllable of word
                        time: 0
                    });
                });
            });
            return lineSyllables;
        });
    }

    // --- SAVE / LOAD PROJECT ---
    document.getElementById('saveProjectBtn').addEventListener('click', () => {
        if (!state.lyricsData || state.lyricsData.length === 0) return alert(t('alert_save_empty'));
        const payload = JSON.stringify({ lyrics: state.lyricsData, audioName: state.audioFileName });
        const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(payload);
        const dlAnchorElem = document.createElement('a');
        dlAnchorElem.setAttribute("href", dataStr);
        dlAnchorElem.setAttribute("download", "karaoke_project.json");
        dlAnchorElem.click();
    });

    document.getElementById('loadProjectBtn').addEventListener('click', () => {
        document.getElementById('loadProjectInput').click();
    });

    setupBtn.addEventListener('click', () => {
        const text = lyricsInput.value;
        if (!text) return alert(t('alert_lyrics'));
        
        state.lyricsData = processLyrics(text);
        renderEditor();
        saveState();
    });

    document.getElementById('introOffset').addEventListener('change', saveState);

    document.getElementById('loadProjectInput').addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = function(evt) {
            try {
                const content = evt.target.result;
                let parsed;
                if (content.trim().startsWith('[')) {
                    parsed = JSON.parse(content);
                } else {
                    const obj = JSON.parse(content);
                    parsed = obj.lyrics || obj;
                    if (obj.audioName) state.audioFileName = obj.audioName;
                }
                state.lyricsData = parsed;
                alert(t('alert_import_ok') + "\\n" + t('msg_audio_warn').replace("[FILE]", (state.audioFileName || "audio.mp3")));
                renderEditor();
            } catch (err) {
                alert(t('alert_import_err'));
            }
        };
        reader.readAsText(file);
        e.target.value = ''; // Reset input
    });

    function buildLineString(line) {
        let str = "";
        line.forEach((s, idx) => {
            str += s.text;
            if (s.space_after) str += " ";
            else if (idx < line.length - 1) str += "-";
        });
        return str;
    }

    const importHtmlBtn = document.getElementById('importHtmlBtn');
    const importHtmlInput = document.getElementById('importHtmlInput');

    importHtmlBtn.addEventListener('click', () => importHtmlInput.click());

    importHtmlInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (evt) => {
            const content = evt.target.result;
            // Match "const data = [[...]];" or "const lyricsData = [[...]];"
            const match = content.match(/(?:const|var|let)\s+(?:lyricsData|data)\s*=\s*(\[\[[\s\S]*?\]\]);/);
            if (match && match[1]) {
                try {
                    const parsed = JSON.parse(match[1]);
                    state.lyricsData = parsed;
                    alert(t('alert_import_ok'));
                    renderEditor();
                    switchStep('edit');
                    saveState();
                } catch(err) {
                    alert(t('alert_import_err'));
                }
            } else {
                alert(t('alert_import_err') + " (No record found)");
            }
        };
        reader.readAsText(file);
        e.target.value = '';
    });

    function parseLineString(str) {
        const words = str.trim().split(/\s+/);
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
                saveState();
            });
            
            lineDiv.appendChild(input);
            editorContent.appendChild(lineDiv);
        });
    }

    // --- NAVIGATION ---
    let animationFrameId = null;

    document.querySelectorAll('.step-pill').forEach(pill => {
        pill.addEventListener('click', () => {
            const step = pill.dataset.step;
            switchStep(step);
        });
    });

    function switchStep(step) {
        mainAudio.pause();
        mainAudio.playbackRate = 1.0;
        state.currentStep = step;
        document.querySelectorAll('.step-pill').forEach(p => p.classList.remove('active'));
        document.querySelector(`[data-step="${step}"]`).classList.add('active');
        
        document.querySelectorAll('.view-panel').forEach(p => p.classList.add('hidden'));
        document.getElementById(`${step}View`).classList.remove('hidden');
        
        if (step === 'sync') {
            prepareSync();
        } else if (step === 'preview') {
            mainAudio.currentTime = 0;
            preparePreview();
            cacheSyllablePositions();
            startAnimationLoop();
        } else {
            if (animationFrameId) cancelAnimationFrame(animationFrameId);
            animationFrameId = null;
            ball.style.display = 'none';
        }
    }

    // --- SYNC MODE ---
    function prepareSync() {
        const container = document.getElementById('syncContent');
        container.innerHTML = `<h3>${t('sync_title')}</h3>
        <p>${t('sync_desc')} Ou annulez avec RETOUR ARRIÈRE.</p>
        <div style="display: flex; gap: 10px; justify-content: center; margin-bottom: 20px;">
            <button id="btnUndo" class="secondary">⬅️ Annuler (Retour Arr.)</button>
            <button id="btnSpeed" class="secondary">Vitesse: 1.0x</button>
            <button id="btnResetSync" style="background: var(--danger);">Recommencer</button>
        </div>`;
        
        state.flatSyllables = [];
        state.syncIndex = 0;
        
        state.lyricsData.forEach((line, lIdx) => {
            const div = document.createElement('div');
            div.className = 'cal-line';
            div.id = `sync-l-${lIdx}`;
            
            line.forEach((syl, sIdx) => {
                const span = document.createElement('span');
                span.className = 'cal-syl';
                span.id = `sync-syl-${lIdx}-${sIdx}`;
                span.innerHTML = syl.text + (syl.space_after ? "&nbsp;" : "");
                div.appendChild(span);
                
                state.flatSyllables.push({
                    el: span,
                    lIdx: lIdx,
                    sIdx: sIdx,
                    data: syl
                });
            });
            container.appendChild(div);
        });
        updateSyncHighlight();
        setTimeout(cacheSyllablePositions, 100);
    }

    document.addEventListener('click', (e) => {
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
                saveState();
            }
        } else if (e.target.id === 'btnPreviewPlay') {
            if (mainAudio.paused) mainAudio.play();
            else mainAudio.pause();
        } else if (e.target.id === 'btnOpenPlayer') {
            launchPlayer();
        } else if (e.target.id === 'btnToggleBall') {
            state.ballHidden = !state.ballHidden;
            e.target.innerHTML = state.ballHidden ? '⚪ Balle: OFF' : '🔴 Balle: ON';
            if (state.ballHidden) ball.style.display = 'none';
        }
    });

    function undoSync() {
        if (state.syncIndex > 0) {
            state.syncIndex--;
            const item = state.flatSyllables[state.syncIndex];
            item.data.time = 0;
            item.el.classList.remove('synced');
            item.el.style.color = '';
            item.el.style.textShadow = '';
            if (state.syncIndex > 0) {
                mainAudio.currentTime = state.flatSyllables[state.syncIndex - 1].data.time;
            } else {
                mainAudio.currentTime = 0;
            }
            updateSyncHighlight();
        }
    }

    function updateSyncHighlight() {
        state.flatSyllables.forEach((s, idx) => {
            s.el.classList.toggle('active', idx === state.syncIndex);
        });
        
        if (state.flatSyllables[state.syncIndex]) {
            const currentLineIdx = state.flatSyllables[state.syncIndex].lIdx;
            document.querySelectorAll('.cal-line').forEach((l, i) => {
                l.classList.toggle('active', i === currentLineIdx);
                if (i === currentLineIdx) l.scrollIntoView({ behavior: 'smooth', block: 'center' });
            });
        }
    }

    window.addEventListener('keydown', (e) => {
        if (e.code === 'Enter') {
            e.preventDefault();
            if (mainAudio.paused) mainAudio.play();
            else mainAudio.pause();
        }

        if (state.currentStep === 'sync') {
            if (e.code === 'Backspace') {
                e.preventDefault();
                undoSync();
            } else if (e.code === 'Space') {
                e.preventDefault();
                if (state.syncIndex < state.flatSyllables.length) {
                    const item = state.flatSyllables[state.syncIndex];
                    item.data.time = parseFloat(mainAudio.currentTime.toFixed(2));
                    item.el.classList.add('synced');
                    item.el.style.color = 'var(--success)';
                    item.el.style.textShadow = '0 0 10px var(--success)';
                    
                    state.syncIndex++;
                    updateSyncHighlight();
                    saveState();
                    
                    if (state.syncIndex >= state.flatSyllables.length) {
                        alert(t('alert_sync_done'));
                        switchStep('preview');
                    }
                }
            }
        }
    });

    // --- PREVIEW MODE (Bouncing Ball) ---
    function preparePreview() {
        const container = document.getElementById('previewContent');
        
        let hasSync = false;
        state.lyricsData.forEach(line => line.forEach(s => { if (s.time > 0) hasSync = true; }));
        
        if (!hasSync) {
            container.innerHTML = `<div style="text-align: center; color: var(--danger); padding: 50px;">
                <h3>⚠️ Aucune Synchronisation</h3>
                <p>Vous devez d'abord aller dans l'étape "2. Synchronisation" et enregistrer le timing avec la touche Espace avant de pouvoir voir l'aperçu !</p>
            </div>`;
            return;
        }

        container.innerHTML = `<div style="margin-bottom: 20px; display: flex; gap: 15px; flex-wrap: wrap; justify-content: center;">
            <button id="btnPreviewPlay" style="font-size: 1.2rem; padding: 10px 30px; border-radius: 30px; box-shadow: 0 4px 15px rgba(250, 204, 21, 0.4);">
                ▶️ Tester le Rythme
            </button>
            <button id="btnToggleBall" class="secondary" style="font-size: 1.2rem; padding: 10px 30px; border-radius: 30px;">
                ${state.ballHidden ? '⚪ Balle: OFF' : '🔴 Balle: ON'}
            </button>
            <button id="btnOpenPlayer" class="secondary" style="font-size: 1.2rem; padding: 10px 30px; border-radius: 30px; background: var(--success); color: white;">
                🎓 Lancer la Page Élèves (Propre)
            </button>
        </div>
        <p style="font-size: 0.8rem; opacity: 0.5;">(L'audio repart au début automatiquement quand vous arrivez ici)</p>`;
        
        state.lyricsData.forEach((line, lIdx) => {
            const div = document.createElement('div');
            div.className = 'cal-line';
            div.id = `prev-l-${lIdx}`;
            line.forEach((syl, sIdx) => {
                const span = document.createElement('span');
                span.className = 'cal-syl';
                span.id = `prev-syl-${lIdx}-${syl.sIdx || sIdx}`;
                span.innerHTML = syl.text + (syl.space_after ? "&nbsp;" : "");
                div.appendChild(span);
            });
            container.appendChild(div);
        });
    }

    function getBallTargetPos(element) {
        const rect = element.getBoundingClientRect();
        const containerRect = workspace.getBoundingClientRect();
        return {
            x: rect.left - containerRect.left + (rect.width / 2) + workspace.scrollLeft,
            y: rect.top - containerRect.top - 20 + workspace.scrollTop
        };
    }

    function cacheSyllablePositions() {
        if (state.currentStep !== 'preview' && state.currentStep !== 'sync') return;
        if (!state.flatSyllables || state.flatSyllables.length === 0) return;
        
        state.flatSyllables.forEach(item => {
            const pos = getBallTargetPos(item.el);
            item.cachedX = pos.x;
            item.cachedY = pos.y;
        });
    }

    window.addEventListener('resize', cacheSyllablePositions);

    function startAnimationLoop() {
        if (animationFrameId) cancelAnimationFrame(animationFrameId);
        
        function update() {
            if (state.currentStep !== 'preview') return;
            const now = mainAudio.currentTime;
            
            // 1. Countdown logic
            if (now >= state.introOffset - 3 && now < state.introOffset - 2) {
                countdownEl.innerText = "3";
                countdownEl.style.display = 'block';
            } else if (now >= state.introOffset - 2 && now < state.introOffset - 1) {
                countdownEl.innerText = "2";
            } else if (now >= state.introOffset - 1 && now < state.introOffset) {
                countdownEl.innerText = "1";
            } else {
                countdownEl.style.display = 'none';
            }

            // 2. Lyrics & Ball
            let active = null;
            let activeLine = -1;
            
            for (let i = state.flatSyllables.length - 1; i >= 0; i--) {
                const item = state.flatSyllables[i];
                if (item.data.time > 0 && now >= item.data.time) {
                    active = item;
                    activeLine = item.lIdx;
                    break;
                }
            }

            if (active) {
                if (activeLine !== state.lastPreviewLine) {
                    state.lastPreviewLine = activeLine;
                    const lineEl = document.getElementById(`prev-l-${activeLine}`);
                    if (lineEl) lineEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
                
                state.flatSyllables.forEach(item => {
                    item.el.classList.toggle('active', item.data.time > 0 && item.data.time <= now);
                });

                if (!state.ballHidden) {
                    ball.style.display = 'block';
                    ball.style.transform = `translate3d(${active.cachedX}px, ${active.cachedY}px, 0)`;
                } else {
                    ball.style.display = 'none';
                }
            } else {
                ball.style.display = 'none';
            }

            animationFrameId = requestAnimationFrame(update);
        }
        animationFrameId = requestAnimationFrame(update);
    }

    function launchPlayer() {
        const win = window.open('', '_blank');
        const playerHtml = generateExportHtml(state.audioUrl);
        win.document.open();
        win.document.write(playerHtml);
        win.document.close();
    }

    function generateExportHtml(dataOverride = null, projectName = "karaoke_final", startBallHidden = false) {
        const audioSrc = state.audioFileName || "audio.mp3";
        const displayTitle = projectName || state.audioFileName || 'Classe';
        return `<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Karaoké - ${displayTitle}</title>
    <style>
        body { 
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
        }
        #viewport {
            flex: 1;
            overflow: hidden;
            position: relative;
        }
        #track { 
            padding: 50vh 0;
            transition: transform 0.6s cubic-bezier(0.2, 0, 0.2, 1); 
            will-change: transform;
            position: relative;
        }
        .line { 
            opacity: 0.3; 
            font-size: 2.3rem; 
            margin: 1.2rem 0; 
            transition: all 0.5s; 
            transform: scale(0.9);
        }
        .line.active { 
            opacity: 1; 
            color: #facc15; 
            transform: scale(1.1); 
            text-shadow: 0 0 30px rgba(250, 204, 21, 0.4); 
            animation: pulse 2.2s infinite;
        }
        @keyframes pulse { 0% { opacity: 1; } 50% { opacity: 0.8; } 100% { opacity: 1; } }
        .syl.highlight { 
            background: rgba(250, 204, 21, 0.15);
            border-radius: 4px;
            padding: 0 2px;
        }
        .syl.active { 
            text-shadow: 0 0 15px #facc15; 
            font-weight: bold; 
            color: #fff;
        }
        #ball { 
            position: absolute; 
            width:16px; 
            height:16px; 
            background:#ef4444; 
            border-radius:50%; 
            box-shadow: 0 0 15px #ef4444; 
            transition: transform 0.1s linear; 
            pointer-events:none; 
            z-index: 100; 
            display:none; 
            will-change: transform;
        }
        #controls { 
            position: fixed; 
            bottom: 30px; 
            width: 100%; 
            display: flex; 
            justify-content: center; 
            gap: 15px; 
            opacity: 0.05; 
            transition: 0.6s; 
            z-index: 1000; 
        }
        #controls:hover { opacity: 1; }
        button { background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); color: white; padding: 10px 18px; border-radius: 30px; cursor: pointer; backdrop-filter: blur(10px); font-size: 0.9rem; }
        button:hover { background: rgba(255,255,255,0.2); }
        button.active { background: #ef4444; border-color: #ef4444; }
        #progress-container {
            position: fixed;
            bottom: 85px;
            width: 80%;
            left: 10%;
            height: 6px;
            background: rgba(255,255,255,0.1);
            border-radius: 3px;
            cursor: pointer;
            opacity: 0.1;
            transition: 0.3s;
            z-index: 1000;
        }
        #progress-container:hover { opacity: 1; height: 10px; }
        #progress-bar {
            height: 100%;
            background: #22c55e;
            width: 0%;
            border-radius: 3px;
            position: relative;
        }
        #lyrics-marker {
            position: absolute;
            top: 0;
            width: 2px;
            height: 100%;
            background: #facc15;
            box-shadow: 0 0 5px #facc15;
            display: none;
        }
        #countdown { position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); font-size: 18rem; color: #facc15; opacity: 0.6; display: none; font-weight: 900; pointer-events:none; z-index: 50; text-shadow: 0 0 50px rgba(0,0,0,0.5); }
    </style>
</head>
<body>
    <div id="countdown"></div>
    <div id="ball"></div>
    <div id="viewport">
        <div id="track"></div>
    </div>
    <div id="progress-container">
        <div id="progress-bar">
            <div id="lyrics-marker"></div>
        </div>
    </div>
    <div id="controls">
        <button id="prevBtn" title="Ligne Précédente">⏮️</button>
        <button id="playBtn">⏯️ Play/Pause</button>
        <button id="nextBtn" title="Ligne Suivante">⏭️</button>
        <button id="toggleBallBtn">🔴 Balle: ON</button>
        <button id="resetBtn">🔄 Recommencer</button>
    </div>
    <audio id="player" src="${audioSrc}"></audio>
    <script>
        const data = ${JSON.stringify(state.lyricsData)};
        const player = document.getElementById('player');
        const track = document.getElementById('track');
        const ball = document.getElementById('ball');
        const countdownEl = document.getElementById('countdown');
        const viewport = document.getElementById('viewport');
        const progBar = document.getElementById('progress-bar');
        const progCont = document.getElementById('progress-container');
        const marker = document.getElementById('lyrics-marker');
        
        // Find lyrics bounds
        let lastTime = 0;
        data.forEach(l => l.forEach(s => { if(s.time > lastTime) lastTime = s.time; }));

        data.forEach((line, lIdx) => {
            const div = document.createElement('div');
            div.className = 'line';
            div.id = 'line-' + lIdx;
            line.forEach((s, sIdx) => {
                const span = document.createElement('span');
                span.className = 'syl';
                span.id = lIdx + "-" + sIdx;
                span.innerHTML = s.text + (s.space_after ? " " : "");
                div.appendChild(span);
            });
            track.appendChild(div);
        });

        player.addEventListener('timeupdate', () => {
            const now = player.currentTime;
            
            // Countdown logic
            let firstTime = Infinity;
            data.forEach(l => l.forEach(s => { if(s.time > 0 && s.time < firstTime) firstTime = s.time; }));
            const diff = firstTime - now;
            if (diff > 0 && diff <= 3) {
                countdownEl.innerText = Math.ceil(diff);
                countdownEl.style.display = 'block';
            } else {
                countdownEl.style.display = 'none';
            }

            let activeLineIdx = -1;
            let activeSyl = null;
            data.forEach((line, lIdx) => { 
                line.forEach((s, sIdx) => { 
                    if (now >= s.time && s.time > 0) {
                        activeLineIdx = lIdx;
                        activeSyl = {lIdx, sIdx};
                    }
                });
            });

            if(activeLineIdx === -1 && data.length > 0) activeLineIdx = 0; // Center first line initially

            if(activeLineIdx !== -1) {
                // Update lines
                const linesArr = document.querySelectorAll('.line');
                linesArr.forEach((l, i) => {
                    l.classList.toggle('active', i === activeLineIdx);
                });

                // Smooth Scroll
                const activeLineEl = document.getElementById('line-' + activeLineIdx);
                if (activeLineEl) {
                    const viewportCenter = viewport.offsetHeight / 2;
                    const lineCenter = activeLineEl.offsetTop + activeLineEl.offsetHeight / 2;
                    const scrollOffset = viewportCenter - lineCenter;
                    track.style.transform = "translateY(" + scrollOffset + "px)";
                }

                // Highlights
                document.querySelectorAll('.syl').forEach(s => {
                    s.classList.remove('active');
                    s.classList.remove('highlight');
                });

                if (activeSyl) {
                    const sylEl = document.getElementById(activeSyl.lIdx + "-" + activeSyl.sIdx);
                    if (sylEl) {
                        sylEl.classList.add('active');

                        // Ball Position
                        if (window.ballEnabled !== false) {
                            const r = sylEl.getBoundingClientRect();
                            ball.style.display = 'block';
                            ball.style.transform = "translate3d(" + (r.left + r.width/2 - 8) + "px, " + (r.top - 25) + "px, 0)";
                        } else {
                            ball.style.display = 'none';
                        }
                    }

                    // Highlight whole line syllables that were already played
                    data[activeSyl.lIdx].forEach((s, idx) => {
                        if (now >= s.time && s.time > 0) {
                            const playedSyl = document.getElementById(activeSyl.lIdx + "-" + idx);
                            if(playedSyl) playedSyl.classList.add('highlight');
                        }
                    });
                }
            }

            // Progress Bar Update
            if (player.duration) {
                const perc = (now / player.duration) * 100;
                progBar.style.width = perc + "%";
            }
        });

        player.onloadedmetadata = () => {
             if (player.duration && lastTime > 0) {
                 const markerPos = (lastTime / player.duration) * 100;
                 marker.style.left = markerPos + "%";
                 marker.style.display = 'block';
             }
        };

        progCont.onclick = (e) => {
            const rect = progCont.getBoundingClientRect();
            const clickPos = (e.clientX - rect.left) / rect.width;
            player.currentTime = clickPos * player.duration;
        };

        document.getElementById('playBtn').onclick = () => {
            if(player.paused) player.play(); else player.pause();
        };
        document.getElementById('resetBtn').onclick = () => {
            player.currentTime = 0;
            player.play();
        };
        
        function seekLine(dir) {
             const now = player.currentTime;
             let currentIdx = -1;
             data.forEach((line, lIdx) => { line.forEach(s => { if(now >= s.time && s.time > 0) currentIdx = lIdx; }); });
             
             let targetIdx = currentIdx + dir;
             if (targetIdx < 0) targetIdx = 0;
             if (targetIdx >= data.length) targetIdx = data.length - 1;
             
             // Find first syllable with time in target line
             const targetLine = data[targetIdx];
             const firstSyl = targetLine.find(s => s.time > 0);
             if (firstSyl) {
                 player.currentTime = firstSyl.time;
                 if (player.paused) player.play();
             }
        }

        document.getElementById('prevBtn').onclick = () => seekLine(-1);
        document.getElementById('nextBtn').onclick = () => seekLine(1);

        const toggleBallBtn = document.getElementById('toggleBallBtn');
        window.ballEnabled = ${!startBallHidden};
        toggleBallBtn.innerHTML = window.ballEnabled ? "🔴 Balle: ON" : "⚪ Balle: OFF";
        toggleBallBtn.onclick = () => {
            window.ballEnabled = !window.ballEnabled;
            toggleBallBtn.innerHTML = window.ballEnabled ? "🔴 Balle: ON" : "⚪ Balle: OFF";
            if (!window.ballEnabled) ball.style.display = 'none';
        };
        window.addEventListener('keydown', (e) => {
            if(e.code === 'Space' || e.code === 'Enter') {
                e.preventDefault();
                if(player.paused) player.play(); else player.pause();
            }
            if(e.code === 'ArrowLeft') seekLine(-1);
            if(e.code === 'ArrowRight') seekLine(1);
        });
        
        // Auto-pause at start to let teacher lead
        console.log('Player ready with dynamic scrolling');
    <\\/script>
</body>
</html>`;
    }

    // --- EXPORT ---
    document.getElementById('exportBtn').addEventListener('click', () => {
        const overlay = document.getElementById('exportOverlay');
        const area = document.getElementById('exportArea');
        const nameInput = document.getElementById('projectNameInput');

        // Suggest a name based on the audio file (remove extension)
        if (state.audioFileName) {
            nameInput.value = state.audioFileName.replace(/\.[^/.]+$/, "");
        } else {
            nameInput.value = "karaoke_final";
        }
        
        const template = generateExportHtml(null, nameInput.value, state.ballHidden);
        
        area.value = template;
        document.getElementById('exportAudioWarning').innerText = t('msg_audio_warn').replace("[FILE]", (state.audioFileName || "audio.mp3"));
        overlay.style.display = 'flex';
    });

    // Update code template if name changes
    document.getElementById('projectNameInput').addEventListener('input', (e) => {
        const area = document.getElementById('exportArea');
        area.value = generateExportHtml(null, e.target.value);
    });

    document.getElementById('downloadBtn').addEventListener('click', () => {
        const content = document.getElementById('exportArea').value;
        const projectName = document.getElementById('projectNameInput').value || "karaoke_final";
        const dataStr = "data:text/html;charset=utf-8," + encodeURIComponent(content);
        const dl = document.createElement('a');
        dl.setAttribute("href", dataStr);
        dl.setAttribute("download", projectName + ".html");
        dl.click();
    });

    document.getElementById('closeExportBtn').addEventListener('click', () => {
        document.getElementById('exportOverlay').style.display = 'none';
    });

</script>
</body>
</html>"""

with open('karaoke_studio.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Karaoke Studio created!")
