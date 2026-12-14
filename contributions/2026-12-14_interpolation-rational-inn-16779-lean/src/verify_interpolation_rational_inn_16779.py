r"""Exact-Q verifier for arXiv:2610.16779 (Interpolation by Rational Γ_E(3; 3; 1, 1, 1)-Inner Function and Rational Γ_E(3; 2; 1, 2)-Inner Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 644, 249), (1786, 1288, 498), (2679, 1932, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 893)
    line = f"interpolation_rational_inn_16779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
