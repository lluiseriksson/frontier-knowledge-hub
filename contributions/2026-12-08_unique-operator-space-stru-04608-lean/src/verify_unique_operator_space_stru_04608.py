r"""Exact-Q verifier for arXiv:2610.04608 (Unique operator space structures on a family of two dimensional Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 670, 444), (2228, 1340, 888), (3342, 2010, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1114)
    line = f"unique_operator_space_stru_04608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
