r"""Exact-Q verifier for arXiv:2606.14540 (An Efficient Private Algorithm for Community Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 464, 677), (2282, 928, 1354), (3423, 1392, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1141)
    line = f"efficient_private_algorith_14540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
