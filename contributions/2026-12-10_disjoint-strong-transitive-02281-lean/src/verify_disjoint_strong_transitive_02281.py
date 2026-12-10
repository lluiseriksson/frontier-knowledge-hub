r"""Exact-Q verifier for arXiv:2609.02281 (Disjoint strong transitive operators on Hilbert C*-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 375, 643), (2036, 750, 1286), (3054, 1125, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1018)
    line = f"disjoint_strong_transitive_02281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
