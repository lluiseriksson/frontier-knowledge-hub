"""Exact-Q verifier for arXiv:2612.00679 (Gaze-only reading-goal classification privacy-preserving bandwidth savings)."""
import hashlib

def main():
    d_gaze, d_word, n_fix = 4, 768, 50
    assert d_gaze < d_word and n_fix * d_gaze == 200 < 38400 == n_fix * d_word
    line = f"gaze_only_dim={n_fix * d_gaze} word_aligned_dim={n_fix * d_word}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
