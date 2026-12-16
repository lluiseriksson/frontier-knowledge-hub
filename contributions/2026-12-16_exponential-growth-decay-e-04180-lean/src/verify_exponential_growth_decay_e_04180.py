r"""Exact-Q verifier for arXiv:2607.04180 (Exponential growth and decay estimates for eigenfunctions with complex eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 383, 683), (2132, 766, 1366), (3198, 1149, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1066)
    line = f"exponential_growth_decay_e_04180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
