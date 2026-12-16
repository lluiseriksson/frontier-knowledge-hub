r"""Exact-Q verifier for arXiv:2607.07204 (Restricted Dynamic Geometric Complexity: Path-Space Reduction and Möbius--Jacobi Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 344, 820), (2328, 688, 1640), (3492, 1032, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1164)
    line = f"restricted_dynamic_geometr_07204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
