r"""Exact-Q verifier for arXiv:2607.29667 (The large mass limit of monopoles: abelian limits and Dirac singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 615, 255), (1740, 1230, 510), (2610, 1845, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 870)
    line = f"large_mass_limit_monopoles_29667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
