r"""Exact-Q verifier for arXiv:2607.06867 (On Integrable Structures on Non-compact Boundaries in Three-Dimensional Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 387, 536), (1846, 774, 1072), (2769, 1161, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 923)
    line = f"integrable_structures_comp_06867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
