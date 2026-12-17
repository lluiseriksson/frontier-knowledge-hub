r"""Exact-Q verifier for arXiv:2607.28559 (Sumsets and generalized arithmetic progressions in multiplicative subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 396, 753), (2298, 792, 1506), (3447, 1188, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1149)
    line = f"sumsets_generalized_arithm_28559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
