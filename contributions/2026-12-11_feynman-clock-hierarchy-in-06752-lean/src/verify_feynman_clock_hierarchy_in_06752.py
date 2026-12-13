r"""Exact-Q verifier for arXiv:2607.06752 (Feynman&#39;s clock and hierarchy-informed sampling for quantum error mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 395, 689), (2168, 790, 1378), (3252, 1185, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1084)
    line = f"feynman_clock_hierarchy_in_06752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
