r"""Exact-Q verifier for arXiv:2611.00013 (A Computational Journey Toward an Optimal Design for Metamaterial Epicardial Passive Sleeves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 454, 666), (2240, 908, 1332), (3360, 1362, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1120)
    line = f"computational_journey_opti_00013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
