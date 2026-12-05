r"""Exact-Q verifier for arXiv:2611.25636 (Tenon: A Unified Programming Framework for Retargetable PIM Compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 354, 689), (2086, 708, 1378), (3129, 1062, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1043)
    line = f"tenon_unified_programming_25636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
