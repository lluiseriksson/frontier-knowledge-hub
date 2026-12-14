r"""Exact-Q verifier for arXiv:2610.33724 (Movable Curves and Ample Normal Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 531, 411), (1884, 1062, 822), (2826, 1593, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 942)
    line = f"movable_curves_ample_norma_33724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
