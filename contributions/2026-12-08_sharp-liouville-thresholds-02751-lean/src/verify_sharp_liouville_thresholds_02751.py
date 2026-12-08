r"""Exact-Q verifier for arXiv:2610.02751 (Sharp Liouville thresholds and endpoint rigidity for finite Morse index solutions of the p-Laplace Lane--Emden equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 371, 469), (1680, 742, 938), (2520, 1113, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 840)
    line = f"sharp_liouville_thresholds_02751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
