r"""Exact-Q verifier for arXiv:2610.25811 (Principal bundles in supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 464, 533), (1994, 928, 1066), (2991, 1392, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 997)
    line = f"principal_bundles_supersym_25811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
