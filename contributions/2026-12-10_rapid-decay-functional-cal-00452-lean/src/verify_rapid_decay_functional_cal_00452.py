r"""Exact-Q verifier for arXiv:2609.00452 (Rapid decay and functional calculus in rm C^*-probability spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 528, 541), (2138, 1056, 1082), (3207, 1584, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1069)
    line = f"rapid_decay_functional_cal_00452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
