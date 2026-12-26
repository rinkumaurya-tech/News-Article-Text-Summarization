import re

def calculate_metrics(orig, summ):
    ow, sw = len(orig.split()), len(summ.split())
    comp = max(0, round((1 - (sw / max(1, ow))) * 100, 1))
    return ow, sw, comp, max(1, round((ow - sw) / 200, 1))

def analyze_tone(text):
    pos = {'growth','success','win','boost','profit','innovation','improve','peace','gain','strong','record'}
    neg = {'crisis','loss','drop','crash','war','attack','fail','risk','decline','fear','threat','death'}
    w = set(re.findall(r'\b[a-zA-Z]+\b', text.lower()))
    return "Positive 🟢" if len(w & pos) > len(w & neg) else ("Negative 🔴" if len(w & neg) > len(w & pos) else "Neutral 🟡")
