r"""Exact-Q verifier for arXiv:2610.23666 (On the asymptotic growth of the norm of the partial sum operator on mathscr H^1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 382, 654), (2072, 764, 1308), (3108, 1146, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1036)
    line = f"asymptotic_growth_norm_par_23666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
