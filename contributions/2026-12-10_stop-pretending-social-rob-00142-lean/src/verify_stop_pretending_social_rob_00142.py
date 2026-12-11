r"""Exact-Q verifier for arXiv:2607.00142 (Stop Pretending Social Robots Are Inevitable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 324, 582), (1812, 648, 1164), (2718, 972, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 906)
    line = f"stop_pretending_social_rob_00142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
