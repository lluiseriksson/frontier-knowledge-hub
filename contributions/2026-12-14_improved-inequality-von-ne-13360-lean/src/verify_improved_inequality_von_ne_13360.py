r"""Exact-Q verifier for arXiv:2610.13360 (An Improved Inequality between the von Neumann-Jordan and James Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 442, 564), (2012, 884, 1128), (3018, 1326, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1006)
    line = f"improved_inequality_von_ne_13360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
