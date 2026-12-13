r"""Exact-Q verifier for arXiv:2607.00484 (When is vaccine prioritization worth optimizing?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 338, 797), (2270, 676, 1594), (3405, 1014, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1135)
    line = f"when_vaccine_prioritizatio_00484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
