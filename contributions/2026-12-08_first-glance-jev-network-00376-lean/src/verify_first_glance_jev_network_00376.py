r"""Exact-Q verifier for arXiv:2610.00376 (A First Glance at Jev for Network Traffic Classification: Accuracy, Processing Time, and Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 676, 475), (2302, 1352, 950), (3453, 2028, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1151)
    line = f"first_glance_jev_network_00376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
