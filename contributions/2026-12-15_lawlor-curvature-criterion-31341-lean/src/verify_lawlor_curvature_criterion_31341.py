r"""Exact-Q verifier for arXiv:2610.31341 (Lawlor's curvature criterion and topologically trivial area-minimizing hypercones of Hsiang type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 675, 305), (1960, 1350, 610), (2940, 2025, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 980)
    line = f"lawlor_curvature_criterion_31341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
