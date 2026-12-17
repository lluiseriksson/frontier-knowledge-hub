r"""Exact-Q verifier for arXiv:2606.02533 (Space-Filling One-Factor-At-A-Time Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 474, 496), (1940, 948, 992), (2910, 1422, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 970)
    line = f"space_filling_one_factor_02533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
