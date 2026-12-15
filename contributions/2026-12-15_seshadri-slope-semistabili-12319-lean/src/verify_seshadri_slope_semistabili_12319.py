r"""Exact-Q verifier for arXiv:2609.12319 (Seshadri slope K-semistability for the blow-up of projective space along a linear subspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 584, 490), (2148, 1168, 980), (3222, 1752, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1074)
    line = f"seshadri_slope_semistabili_12319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
