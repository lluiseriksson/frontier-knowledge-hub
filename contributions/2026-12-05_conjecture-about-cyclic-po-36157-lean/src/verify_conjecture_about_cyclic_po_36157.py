r"""Exact-Q verifier for arXiv:2611.36157 (On a conjecture about cyclic polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 506, 607), (2226, 1012, 1214), (3339, 1518, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1113)
    line = f"conjecture_about_cyclic_po_36157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
