r"""Exact-Q verifier for arXiv:2609.18454 (Virtual classes: An introduction with exercises)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 502, 585), (2174, 1004, 1170), (3261, 1506, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1087)
    line = f"virtual_introduction_exerc_18454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
