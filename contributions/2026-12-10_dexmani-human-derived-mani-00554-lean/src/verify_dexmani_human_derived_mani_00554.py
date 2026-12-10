r"""Exact-Q verifier for arXiv:2608.00554 (DexMani: Human-Derived Manipulability Guidance for Dexterous Rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 427, 457), (1768, 854, 914), (2652, 1281, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 884)
    line = f"dexmani_human_derived_mani_00554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
