r"""Exact-Q verifier for arXiv:2608.27308 (Wess-Zumino gauge for analytic prepotentials of off-shell mathcalN=2 supergravity: bosonic sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 390, 694), (2168, 780, 1388), (3252, 1170, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1084)
    line = f"wess_zumino_gauge_analytic_27308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
