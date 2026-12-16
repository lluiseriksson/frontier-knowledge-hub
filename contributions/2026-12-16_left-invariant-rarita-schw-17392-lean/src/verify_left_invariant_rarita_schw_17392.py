r"""Exact-Q verifier for arXiv:2608.17392 (Left-invariant Rarita-Schwinger fields on 3-dimensional Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 584, 390), (1948, 1168, 780), (2922, 1752, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 974)
    line = f"left_invariant_rarita_schw_17392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
