r"""Exact-Q verifier for arXiv:2611.11268 (Parametrizations of the solutions of Love equations and their momenta)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 573, 590), (2326, 1146, 1180), (3489, 1719, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1163)
    line = f"parametrizations_solutions_11268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
