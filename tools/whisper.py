"""Transcribe uncaptioned lectures locally with faster-whisper (CPU int8; the MX150 GPU has too
little memory). Writes materials/transcripts/raw/CCC-<id>.whisper.txt as 'seconds<TAB>text' lines
(CCC = chapter number, taken from the file name), which tools/transcripts.py turns into CXX-VYY.txt.
Run: python -I -X utf8 tools/whisper.py materials/audio/001-wEI5Mm4P21M.webm [more files]
"""
import os, sys
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent / 'yt-transcripts'))  # shared core (private repo alessiomartini/yt-transcripts)
from whisper_core import transcribe



def language(chapter):
    return 'de' if chapter <= 20 else 'en'


# large-v3 on this CPU runs at ~0.25x real time (~7 h per lecture); distil-large-v3 is English only and much
# faster. Override with WHISPER_MODEL=<name>. Default: large-v3 for German, distil-large-v3 for English.
DEFAULT_MODEL = {'de': 'large-v3', 'en': 'distil-large-v3'}
# Names the model tends to mishear; whisper uses the prompt as preceding context.
PROMPTS = {'de': 'Vorlesung von Frederic Schuller, Theoretische Quantenmechanik: Hilbertraum, Spektralsatz, Pfadintegral, Schrödingergleichung, '
       'Dirac, Hamiltonoperator, Clebsch-Gordan, Wasserstoffatom, Banach, Lebesgue.',
       'en': 'Lecture by Frederic Schuller on quantum theory: Banach spaces, Hilbert spaces, measure theory, Lebesgue, '
       'self-adjoint operators, spectral theorem, Stone, Schrödinger, Fourier, Bloch.'}
models = {}
for a in sys.argv[1:]:
    a = Path(a)
    lang = language(int(a.stem.split('-')[0]))
    name = os.environ.get('WHISPER_MODEL', DEFAULT_MODEL[lang])
    if name not in models:
        models[name] = WhisperModel(name, device='cpu', compute_type='int8', cpu_threads=8)
    transcribe(models[name], a, ROOT / 'materials/transcripts/raw' / (a.stem + '.whisper.txt'), lang, PROMPTS[lang])
