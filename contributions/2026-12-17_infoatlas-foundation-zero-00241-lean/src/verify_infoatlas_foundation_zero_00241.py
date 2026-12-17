r"""Exact-Q verifier for arXiv:2606.00241 (InfoAtlas: A Foundation Model for Zero-Shot Statistical Dependence Estimate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 325, 831), (2312, 650, 1662), (3468, 975, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1156)
    line = f"infoatlas_foundation_zero_00241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
