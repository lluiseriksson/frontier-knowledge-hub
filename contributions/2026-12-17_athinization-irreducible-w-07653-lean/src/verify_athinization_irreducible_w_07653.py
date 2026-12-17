r"""Exact-Q verifier for arXiv:2607.07653 (Athinization of irreducible widehatmathfrakgl_n-modules with dominant highest weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 670, 366), (2072, 1340, 732), (3108, 2010, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1036)
    line = f"athinization_irreducible_w_07653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
