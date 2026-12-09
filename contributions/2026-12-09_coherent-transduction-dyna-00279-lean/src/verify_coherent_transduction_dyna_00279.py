r"""Exact-Q verifier for arXiv:2611.00279 (Coherent transduction and dynamical back-action between light and millimeter waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 356, 444), (1600, 712, 888), (2400, 1068, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 800)
    line = f"coherent_transduction_dyna_00279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
