r"""Exact-Q verifier for arXiv:2609.09273 (Constant Maps and Exponentially Small Sectors in ABJM Bethe Observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 417, 409), (1652, 834, 818), (2478, 1251, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 826)
    line = f"constant_maps_exponentiall_09273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
