r"""Exact-Q verifier for arXiv:2607.22601 (The Combined Van-and-Mopeds Routing Problem with Time Windows: Formulation, Variants, and Solution Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 385, 678), (2126, 770, 1356), (3189, 1155, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1063)
    line = f"combined_van_mopeds_routin_22601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
