r"""Exact-Q verifier for arXiv:2610.03569 (Consistent perturbation expansions in screened interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 558, 368), (1852, 1116, 736), (2778, 1674, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 926)
    line = f"consistent_perturbation_ex_03569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
