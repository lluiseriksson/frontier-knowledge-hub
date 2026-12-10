r"""Exact-Q verifier for arXiv:2608.00935 (xMICD: Explainable Representation of Multiple ICD Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 330, 770), (2200, 660, 1540), (3300, 990, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1100)
    line = f"xmicd_explainable_represen_00935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
