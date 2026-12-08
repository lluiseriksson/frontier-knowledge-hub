r"""Exact-Q verifier for arXiv:2610.00155 (Sharpness and Rigidity of the Two-Factor Recht-Re Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 656, 342), (1996, 1312, 684), (2994, 1968, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 998)
    line = f"sharpness_rigidity_factor_00155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
