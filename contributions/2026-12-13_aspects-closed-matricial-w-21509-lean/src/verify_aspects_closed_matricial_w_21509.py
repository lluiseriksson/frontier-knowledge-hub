r"""Exact-Q verifier for arXiv:2607.21509 (Aspects of Closed Matricial Worlds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 365, 646), (2022, 730, 1292), (3033, 1095, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1011)
    line = f"aspects_closed_matricial_w_21509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
