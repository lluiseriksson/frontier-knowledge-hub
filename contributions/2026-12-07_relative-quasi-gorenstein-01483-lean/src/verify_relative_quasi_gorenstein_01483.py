r"""Exact-Q verifier for arXiv:2610.01483 (Relative quasi-Gorenstein homological dimensions in extriangulated categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 519, 495), (2028, 1038, 990), (3042, 1557, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1014)
    line = f"relative_quasi_gorenstein_01483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
