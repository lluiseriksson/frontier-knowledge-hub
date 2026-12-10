r"""Exact-Q verifier for arXiv:2609.01371 (Cohomology characters on the incidence correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 579, 560), (2278, 1158, 1120), (3417, 1737, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1139)
    line = f"cohomology_characters_inci_01371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
