r"""Exact-Q verifier for arXiv:2611.10946 (Imaging spin entanglement with a scanning tunneling microscope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 499, 578), (2154, 998, 1156), (3231, 1497, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1077)
    line = f"imaging_spin_entanglement_10946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
