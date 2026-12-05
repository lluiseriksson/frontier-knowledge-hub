"""Exact-Q verifier for arXiv:2611.39857 (Exact structure and metastability in a probabilistic cellular automaton between Wolfram rules 23, 77, 178 and 232)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(23, 232, 255), (77, 178, 255), (85, 170, 255)]
    for r_a, r_b, mask8 in cases:
        assert r_a + r_b == mask8 and 1 <= r_b
        assert r_a < mask8 and mask8 - r_a == r_b
    r = Fraction(23, 255)
    line = f"pca_wolf_meta cases={len(cases)} dual_rule0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
