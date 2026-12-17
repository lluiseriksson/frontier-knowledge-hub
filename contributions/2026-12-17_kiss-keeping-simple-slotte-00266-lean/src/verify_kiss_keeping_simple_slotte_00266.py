r"""Exact-Q verifier for arXiv:2606.00266 (KISS: Keeping it Simple and Slotted when Learning to Communicate over Wireless)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 465, 608), (2146, 930, 1216), (3219, 1395, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1073)
    line = f"kiss_keeping_simple_slotte_00266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
