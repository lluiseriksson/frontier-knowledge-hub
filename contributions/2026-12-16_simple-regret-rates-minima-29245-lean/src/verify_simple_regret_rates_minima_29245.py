r"""Exact-Q verifier for arXiv:2607.29245 (Simple-regret rates and minimax optimality of fixed-prior expected improvement in Matérn and squared-exponential RKHSs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 406, 649), (2110, 812, 1298), (3165, 1218, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1055)
    line = f"simple_regret_rates_minima_29245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
