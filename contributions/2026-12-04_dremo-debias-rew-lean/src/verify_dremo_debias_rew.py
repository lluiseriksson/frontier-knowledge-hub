"""Exact-Q verifier for arXiv:2612.01849 (Dr.EMO de-biased TTS reward baseline invariance)."""
import hashlib

def main():
    r_pos, r_neg, bias = 25, 17, 9
    assert (r_pos - bias) - (r_neg - bias) == r_pos - r_neg == 8
    line = f"raw_gap={r_pos - r_neg} debiased_gap={(r_pos - bias) - (r_neg - bias)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
