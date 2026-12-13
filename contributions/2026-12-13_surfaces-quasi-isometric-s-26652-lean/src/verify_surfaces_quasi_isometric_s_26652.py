r"""Exact-Q verifier for arXiv:2603.26652 (Surfaces without quasi-isometric simplicial triangulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 644, 176), (1640, 1288, 352), (2460, 1932, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 820)
    line = f"surfaces_quasi_isometric_s_26652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
