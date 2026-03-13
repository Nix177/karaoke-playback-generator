import zipfile
import xml.etree.ElementTree as ET
import json
import re

def parse_mxl_notes(filename):
    with zipfile.ZipFile(filename, 'r') as z:
        xml_name = [n for n in z.namelist() if n.endswith('.xml') and n != 'META-INF/container.xml'][0]
        with z.open(xml_name) as f:
            tree = ET.parse(f)
            root = tree.getroot()
            
            divisions = 1
            for div in root.findall('.//divisions'):
                divisions = int(div.text)
                break
                
            tempo = 112 
            
            time_sec = 0.0
            notes_data = []
            
            for part in root.findall('.//part'):
                for measure in part.findall('.//measure'):
                    for el in measure:
                        if el.tag == 'note':
                            # Check if it's a rest
                            is_rest = el.find('rest') is not None
                            is_grace = el.find('grace') is not None
                            is_chord = el.find('chord') is not None
                            tie_stop = False
                            for tie in el.findall('.//tie'):
                                if tie.get('type') == 'stop':
                                    tie_stop = True

                            duration_el = el.find('duration')
                            duration_sec = 0
                            if duration_el is not None:
                                duration_ticks = int(duration_el.text)
                                duration_beats = duration_ticks / divisions
                                duration_sec = duration_beats * (60.0 / tempo)
                                
                            if not is_rest and not is_grace and not is_chord and not tie_stop and duration_sec > 0:
                                notes_data.append({
                                    'time': time_sec,
                                    'duration': duration_sec
                                })
                                
                            if not is_chord and not is_grace:
                                time_sec += duration_sec
                                
                        elif el.tag == 'backup':
                            duration_el = el.find('duration')
                            if duration_el is not None:
                                duration_sec = (int(duration_el.text) / divisions) * (60.0 / tempo)
                                time_sec -= duration_sec
                        elif el.tag == 'forward':
                            duration_el = el.find('duration')
                            if duration_el is not None:
                                duration_sec = (int(duration_el.text) / divisions) * (60.0 / tempo)
                                time_sec += duration_sec

            return notes_data

syllables_raw = [
    ("Tu", True), ("as", True), ("l'air", True), ("d'un", True), 
    ("va", False), ("ga", False), ("bond", True),
    ("a", False), ("vec", True), ("ton", True), ("grand", True),
    ("pan", False), ("ta", False), ("lon", True),
    ("ta", True), ("canne", True), ("ton", True), 
    ("cha", False), ("peau", True), ("me", False), ("lon", True),
    ("drôle", True), ("de", True), 
    ("bon", False), ("homme", True), ("tout", True), ("en", True), ("noir", True), ("et", True), ("blanc", True),
    ("haut", True), ("comme", True), ("trois", True), ("pommes", True),
    ("sur", True), ("le", True), ("grand", True), ("é", False), ("cran", True),
    ("Tes", True), ("vieil", False), ("les", True), ("chaus", False), ("sures", True), ("trou", False), ("ées", True),
    ("ves", False), ("te", True), ("courte", True), ("et", True), ("é", False), ("tri", False), ("quée", True),
    ("La", True), ("mous", False), ("ta", False), ("che", True), ("bien", True), ("tail", False), ("lée", True),
    ("do", False), ("de", False), ("li", False), ("nant", True), ("quand", True), ("tu", True), ("dé", False), ("am", False), ("bules", True),
    ("te", True), ("dan", False), ("di", False), ("nant", True), ("un", True), ("peu", True), ("ri", False), ("di", False), ("cule", True),
    ("Char", False), ("lie", True), ("Cha", False), ("plin", True), ("de", False), ("vant", True), ("la", True), ("ca", False), ("mé", False), ("ra", True),
    ("sa", False), ("crée", True), ("bo", False), ("bine", True), ("sans", True), ("pa", False), ("roles", True), ("au", True), ("ci", False), ("né", False), ("ma", True),
    ("Char", False), ("lie", True), ("Cha", False), ("plin", True), ("tout", True), ("l'monde", True), ("t'ap", False), ("pelle", True), ("Char", False), ("lot", True),
    ("dans", True), ("tes", True), ("films", True), ("tu", True), ("nous", True), ("fais", True), ("l'grand", True), ("nu", False), ("mé", False), ("ro", True)
]

notes = parse_mxl_notes('CharlieChaplin_page1.mxl')
mapped_data = []

# Intro is exactly 20 seconds. 
intro_offset = 20.0

for i, (text, space) in enumerate(syllables_raw):
    if i < len(notes):
        mapped_data.append({
            'time': round(notes[i]['time'] + intro_offset, 2),
            'text': text,
            'space_after': space
        })

print(f"Notes found: {len(notes)}, Syllables mapped: {len(mapped_data)}")
with open('synced_lyrics.json', 'w', encoding='utf-8') as f:
    json.dump(mapped_data, f, ensure_ascii=False, indent=2)
print("Saved to synced_lyrics.json")
