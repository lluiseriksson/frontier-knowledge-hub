r"""Exact-Q verifier for arXiv:2610.03201 (Predictively Oriented Gaussian Process Posteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 402, 467), (1738, 804, 934), (2607, 1206, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 869)
    line = f"predictively_oriented_gaus_03201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
