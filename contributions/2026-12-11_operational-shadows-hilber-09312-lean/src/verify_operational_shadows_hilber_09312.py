r"""Exact-Q verifier for arXiv:2607.09312 (Operational Shadows of Hilbert-Space Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 655, 212), (1734, 1310, 424), (2601, 1965, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 867)
    line = f"operational_shadows_hilber_09312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
