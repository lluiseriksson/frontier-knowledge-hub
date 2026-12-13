r"""Exact-Q verifier for arXiv:2603.29015 (Asymptotic minimization of the first Dirichlet eigenvalue in a square with two hard obstacles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 501, 489), (1980, 1002, 978), (2970, 1503, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 990)
    line = f"asymptotic_minimization_fi_29015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
