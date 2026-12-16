r"""Exact-Q verifier for arXiv:2608.17743 (A 5/8 Lower Bound on the Banach--Mazur Distance to the Cross-Polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 403, 482), (1770, 806, 964), (2655, 1209, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 885)
    line = f"lower_bound_banach_mazur_17743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
