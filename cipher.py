import collections
import string

def caesar_decode(text, shift):
    """Decodes a string with a given shift."""
    decoded = ""
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            # Shift backwards to decode
            decoded += chr((ord(char) - start - shift) % 26 + start)
        else:
            decoded += char
    return decoded

def get_frequency_score(text):
    """
    Scores text based on how closely it matches English letter frequency.
    Lower scores indicate a better match.
    """
    # Standard English letter frequency (ETAOIN SHRDLU...)
    english_freqs = {
        'a': 0.0817, 'b': 0.0150, 'c': 0.0278, 'd': 0.0425, 'e': 0.1270, 
        'f': 0.0223, 'g': 0.0202, 'h': 0.0609, 'i': 0.0697, 'j': 0.0015, 
        'k': 0.0077, 'l': 0.0403, 'm': 0.0241, 'n': 0.0675, 'o': 0.0751, 
        'p': 0.0193, 'q': 0.0010, 'r': 0.0599, 's': 0.0633, 't': 0.0906, 
        'u': 0.0276, 'v': 0.0098, 'w': 0.0236, 'x': 0.0015, 'y': 0.0197, 'z': 0.0007
    }
    
    text = text.lower()
    counter = collections.Counter(c for c in text if c.islower())
    total = sum(counter.values())
    
    if total == 0:
        return float('inf')

    # Chi-Squared Statistic approximation: 
    # Sum of ((Observed - Expected)^2 / Expected)
    score = 0
    for letter, freq in english_freqs.items():
        observed = counter[letter] / total
        score += ((observed - freq) ** 2) / freq
        
    return score

def crack_caesar(ciphertext):
    """Iterates through all 26 shifts and returns the best candidate."""
    best_guess = ""
    min_score = float('inf')
    best_shift = 0

    for shift in range(26):
        candidate = caesar_decode(ciphertext, shift)
        score = get_frequency_score(candidate)
        
        if score < min_score:
            min_score = score
            best_guess = candidate
            best_shift = shift

    return best_guess, best_shift

# --- Example Usage ---
encrypted_msg = "Gwc nziemzi qv bpm rcvotm, bpm uqopbg rcvotm, bpm tqwv atmmxa bwv qopb."
decoded_msg, shift_used = crack_caesar(encrypted_msg)

print(f"Detected Shift: {shift_used}")
print(f"Decoded Message: {decoded_msg}")
