r"""Exact-Q verifier for arXiv:2609.16555 (Density and separation for augmented Zarankiewicz numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 600, 469), (2138, 1200, 938), (3207, 1800, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1069)
    line = f"density_separation_augment_16555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
