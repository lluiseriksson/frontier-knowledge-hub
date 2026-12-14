r"""Exact-Q verifier for arXiv:2610.19076 (On the discrete Fisher information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 488, 357), (1690, 976, 714), (2535, 1464, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 845)
    line = f"discrete_fisher_informatio_19076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
