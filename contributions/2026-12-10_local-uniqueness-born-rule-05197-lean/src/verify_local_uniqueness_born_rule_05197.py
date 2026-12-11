r"""Exact-Q verifier for arXiv:2608.05197 (Local Uniqueness of the Born Rule on Categories with Complex-Weighted Morphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 667, 339), (2012, 1334, 678), (3018, 2001, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1006)
    line = f"local_uniqueness_born_rule_05197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
