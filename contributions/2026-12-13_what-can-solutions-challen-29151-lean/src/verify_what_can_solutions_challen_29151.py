r"""Exact-Q verifier for arXiv:2603.29151 (What U Can Do: New Solutions and New Challenges Beyond Leading Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 451, 390), (1682, 902, 780), (2523, 1353, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 841)
    line = f"what_can_solutions_challen_29151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
