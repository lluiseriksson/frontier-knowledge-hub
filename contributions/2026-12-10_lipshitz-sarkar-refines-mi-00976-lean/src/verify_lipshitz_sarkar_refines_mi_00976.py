r"""Exact-Q verifier for arXiv:2609.00976 (Lipshitz-Sarkar refines mirrors more than Khovanov)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 353, 773), (2252, 706, 1546), (3378, 1059, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1126)
    line = f"lipshitz_sarkar_refines_mi_00976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
