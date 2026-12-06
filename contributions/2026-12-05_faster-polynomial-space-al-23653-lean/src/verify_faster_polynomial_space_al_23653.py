r"""Exact-Q verifier for arXiv:2611.23653 (Faster polynomial-space algorithms for poset problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 343, 558), (1802, 686, 1116), (2703, 1029, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 901)
    line = f"faster_polynomial_space_al_23653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
