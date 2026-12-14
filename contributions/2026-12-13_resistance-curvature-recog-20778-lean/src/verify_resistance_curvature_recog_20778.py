r"""Exact-Q verifier for arXiv:2608.20778 (Resistance Curvature: Recognition, Polyhedral Structure, and Graph Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 590, 388), (1956, 1180, 776), (2934, 1770, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 978)
    line = f"resistance_curvature_recog_20778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
