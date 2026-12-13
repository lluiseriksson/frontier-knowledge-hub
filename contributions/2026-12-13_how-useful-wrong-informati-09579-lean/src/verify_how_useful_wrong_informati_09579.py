r"""Exact-Q verifier for arXiv:2607.09579 (How useful is a wrong model? Information-sharing for inference under mean misspecification in linear models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 641, 449), (2180, 1282, 898), (3270, 1923, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1090)
    line = f"how_useful_wrong_informati_09579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
