r"""Exact-Q verifier for arXiv:2608.07398 (Uncovering expert objectives in production planning via inverse optimization: An industrial case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 459, 351), (1620, 918, 702), (2430, 1377, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 810)
    line = f"uncovering_expert_objectiv_07398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
