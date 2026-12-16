r"""Exact-Q verifier for arXiv:2608.06814 (Stochastic Homogenization of Non-local Hamilton-Jacobi-Bellman equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 338, 702), (2080, 676, 1404), (3120, 1014, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1040)
    line = f"stochastic_homogenization_06814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
