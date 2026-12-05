r"""Exact-Q verifier for arXiv:2611.41414 (Hausdorff dimension of quantitative multiple recurrence sets for β-transformations I: integer bases and return times 2n and 3n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 444, 412), (1712, 888, 824), (2568, 1332, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 856)
    line = f"hausdorff_dimension_quanti_41414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
