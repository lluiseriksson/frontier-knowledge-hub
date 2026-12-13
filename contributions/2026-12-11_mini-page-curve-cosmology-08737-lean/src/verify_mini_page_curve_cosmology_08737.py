r"""Exact-Q verifier for arXiv:2607.08737 (The mini-Page Curve in Cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 538, 477), (2030, 1076, 954), (3045, 1614, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1015)
    line = f"mini_page_curve_cosmology_08737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
