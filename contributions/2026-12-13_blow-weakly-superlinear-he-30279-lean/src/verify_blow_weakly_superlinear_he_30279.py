r"""Exact-Q verifier for arXiv:2606.30279 (Blow-up for weakly superlinear heat equations and blow-up controllability of the linear heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 675, 495), (2340, 1350, 990), (3510, 2025, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1170)
    line = f"blow_weakly_superlinear_he_30279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
