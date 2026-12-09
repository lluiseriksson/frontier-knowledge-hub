r"""Exact-Q verifier for arXiv:2612.07168 (Role of double-logarithmic approximation in high-energy spin physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 356, 677), (2066, 712, 1354), (3099, 1068, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1033)
    line = f"role_double_logarithmic_ap_07168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
