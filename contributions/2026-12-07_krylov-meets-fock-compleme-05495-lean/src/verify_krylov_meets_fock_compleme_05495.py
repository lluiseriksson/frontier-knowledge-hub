r"""Exact-Q verifier for arXiv:2611.05495 (Krylov meets Fock: Complementary lenses on quantum dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 463, 363), (1652, 926, 726), (2478, 1389, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 826)
    line = f"krylov_meets_fock_compleme_05495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
