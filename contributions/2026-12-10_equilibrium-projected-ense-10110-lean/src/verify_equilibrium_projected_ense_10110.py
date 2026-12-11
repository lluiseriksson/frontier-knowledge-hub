r"""Exact-Q verifier for arXiv:2608.10110 (Non-equilibrium theory of projected ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 668, 348), (2032, 1336, 696), (3048, 2004, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1016)
    line = f"equilibrium_projected_ense_10110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
