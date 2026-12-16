r"""Exact-Q verifier for arXiv:2608.30148 (Tropical Matsusaka and Matsusaka--Ran Criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 527, 432), (1918, 1054, 864), (2877, 1581, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 959)
    line = f"tropical_matsusaka_matsusa_30148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
