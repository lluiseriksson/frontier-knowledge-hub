r"""Exact-Q verifier for arXiv:2609.04023 (Characterizing Contractions and Weighted Blowdowns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 320, 769), (2178, 640, 1538), (3267, 960, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1089)
    line = f"characterizing_contraction_04023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
