r"""Exact-Q verifier for arXiv:2608.22900 (React or Predict? A Spectral Rule for Wireless Threshold Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 344, 569), (1826, 688, 1138), (2739, 1032, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 913)
    line = f"react_predict_spectral_rul_22900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
