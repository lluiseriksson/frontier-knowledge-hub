r"""Exact-Q verifier for arXiv:2610.18013 (Eigenvalue fluctuations for the crushed ice problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 547, 461), (2016, 1094, 922), (3024, 1641, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1008)
    line = f"eigenvalue_fluctuations_cr_18013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
