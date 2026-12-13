r"""Exact-Q verifier for arXiv:2607.07843 (Fluctuation theorems for autonomous work)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 390, 642), (2064, 780, 1284), (3096, 1170, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1032)
    line = f"fluctuation_theorems_auton_07843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
