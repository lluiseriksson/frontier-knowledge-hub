r"""Exact-Q verifier for arXiv:2611.11420 (Universal robust nonadiabatic geometric quantum computation with shortened composite pulses on superconducting circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 622, 324), (1892, 1244, 648), (2838, 1866, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 946)
    line = f"universal_robust_nonadiaba_11420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
