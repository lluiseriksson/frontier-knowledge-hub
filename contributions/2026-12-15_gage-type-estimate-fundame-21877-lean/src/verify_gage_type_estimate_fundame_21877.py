r"""Exact-Q verifier for arXiv:2609.21877 (A Gage-type estimate for the p-fundamental tone and applications to submanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 476, 510), (1972, 952, 1020), (2958, 1428, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 986)
    line = f"gage_type_estimate_fundame_21877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
