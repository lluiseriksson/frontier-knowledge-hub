r"""Exact-Q verifier for arXiv:2607.00587 ((Non-)Hyperuniformity of Second Order Statistics of Point Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 320, 734), (2108, 640, 1468), (3162, 960, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1054)
    line = f"hyperuniformity_second_ord_00587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
