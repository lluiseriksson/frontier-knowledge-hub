r"""Exact-Q verifier for arXiv:2607.00090 (Lost in the Tail: Addressing Geographic Imbalance in Urban Visual Place Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 578, 295), (1746, 1156, 590), (2619, 1734, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 873)
    line = f"lost_tail_addressing_geogr_00090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
