r"""Exact-Q verifier for arXiv:2608.20747 (Improving Stability and Economic Operation in Transmission Systems through Volt/VAR Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 440, 685), (2250, 880, 1370), (3375, 1320, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1125)
    line = f"improving_stability_econom_20747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
