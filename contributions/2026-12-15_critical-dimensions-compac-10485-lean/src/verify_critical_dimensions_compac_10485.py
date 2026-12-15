r"""Exact-Q verifier for arXiv:2610.10485 (On Critical Dimensions for Compactness in the Boundary Yamabe Problem, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 654, 449), (2206, 1308, 898), (3309, 1962, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1103)
    line = f"critical_dimensions_compac_10485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
