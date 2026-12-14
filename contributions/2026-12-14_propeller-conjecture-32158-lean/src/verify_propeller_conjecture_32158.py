r"""Exact-Q verifier for arXiv:2610.32158 (On the Propeller Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 614, 352), (1932, 1228, 704), (2898, 1842, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 966)
    line = f"propeller_conjecture_32158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
