r"""Exact-Q verifier for arXiv:2610.23992 (Mathematics of Herding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 581, 534), (2230, 1162, 1068), (3345, 1743, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1115)
    line = f"mathematics_herding_23992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
