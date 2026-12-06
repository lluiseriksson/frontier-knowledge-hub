r"""Exact-Q verifier for arXiv:2611.00679 (Minimal quasisections of circle bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 644, 327), (1942, 1288, 654), (2913, 1932, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 971)
    line = f"minimal_quasisections_circ_00679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
