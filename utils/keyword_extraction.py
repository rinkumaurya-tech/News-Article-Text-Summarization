import re
from collections import Counter

def get_keywords(text, top_n=8):
    stop = {'the','and','to','of','a','in','is','that','for','on','with','as','are','it','by','at','from','be','this','an','was','have','or','which','has','but','not','were','their','they','his','her','will','would','can','about','into','more','said','says','also'}
    words = [w for w in re.findall(r'\b[a-zA-Z]{4,}\b', text.lower()) if w not in stop]
    return [w.capitalize() for w, _ in Counter(words).most_common(top_n)]
