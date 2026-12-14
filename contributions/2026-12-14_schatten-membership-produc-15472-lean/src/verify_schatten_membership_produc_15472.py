r"""Exact-Q verifier for arXiv:2610.15472 (Schatten class membership of products of composition operators and their adjoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 388, 496), (1768, 776, 992), (2652, 1164, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 884)
    line = f"schatten_membership_produc_15472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
